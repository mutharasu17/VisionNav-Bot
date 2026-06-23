#!/usr/bin/env python3
"""
VisionNav_Bot Detection Node — PHASE 1: Person-Only Tracking
===========================================================

Pipeline:
    /camera/image_raw → YOLOv8n (COCO class 0 only) → Largest person → /target_offset
                     ↓
              Orange colour fallback (if YOLO fails on synthetic primitives)
                     ↓
              Target lock (5-frame hold when person briefly lost)

Design decisions:
    1. PHASE 1 restricts tracking to COCO class 0 (person) only.
       All other objects (bottle, chair, table) are ignored.
    2. YOLOv8n is trained on real-world COCO images.  Synthetic Gazebo
       primitives (smooth boxes, cylinders) may not trigger YOLO with
       high confidence.  Therefore we implement a **colour-based fallback**
       that detects the largest saturated orange blob in HSV space.
    3. Target lock: once a person is detected, the last known bounding box
       is retained for 5 frames even if both YOLO and colour fallback fail.
       This prevents the robot from entering SEARCH mode when the person
       briefly walks behind an object or exits the camera edge.
    4. We filter YOLO results by:
       - Confidence ≥ 0.30
       - Class ID == 0 (person ONLY)
       - Bounding-box area ≥ 500 px (ignore tiny noisy detections)
    5. The model path is resolved robustly using ament_index so the node
       works regardless of the launch working directory.

Topics:
    Subscribers:
        /camera/image_raw  (sensor_msgs/Image)
    Publishers:
        /target_offset      (visionnav_interfaces/TargetOffset)
        /camera/image_annotated (sensor_msgs/Image)
"""
# pyrefly: ignore [missing-import]
import os
import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from visionnav_interfaces.msg import TargetOffset
from cv_bridge import CvBridge
import cv2
import numpy as np
from ultralytics import YOLO

# COCO class IDs we allow the robot to follow
# PHASE 1: Person-only tracking (class 0)
ALLOWED_CLASSES = {0}

# Minimum detection confidence
CONF_THRESH = 0.30

# Minimum bounding-box area in pixels
MIN_AREA_PX = 500

# Target lock: keep tracking person for N frames after losing detection
# Prevents rapid switching when person briefly exits frame
TARGET_LOCK_FRAMES = 5


class DetectionNode(Node):
    def __init__(self):
        super().__init__('detection_node')

        # ── Robust model path resolution ────────────────────────────────────
        # Try workspace root first, then fall back to CWD, then let Ultralytics
        # download to its default cache.
        model_path = self._resolve_model_path()
        self.get_logger().info(f'Loading YOLO model from: {model_path}')
        self.model = YOLO(model_path)
        self.get_logger().info('YOLO model loaded successfully.')

        self.bridge = CvBridge()

        # Subscribe to camera images
        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )

        # Publisher for target offset using custom interface
        self.offset_pub = self.create_publisher(TargetOffset, '/target_offset', 10)

        # Publisher for annotated image
        self.annotated_pub = self.create_publisher(Image, '/camera/image_annotated', 10)

        # Diagnostic counter
        self._frame_count = 0
        self._detection_count = 0
        self._fallback_count = 0

        # ── Target lock mechanism (Phase 1) ─────────────────────────────────
        # Once a person is detected, keep the last known bbox for N frames
        # even if YOLO + colour fallback both fail.  This prevents the robot
        # from immediately entering SEARCH mode when the person briefly walks
        # behind another object or exits the camera edge.
        self._locked_box = None
        self._locked_class = -1
        self._lock_frames_remaining = 0
        self._lock_max_frames = TARGET_LOCK_FRAMES

        self.get_logger().info(
            'PHASE 1 — Person-Only Tracking enabled. '
            f'Allowed COCO classes: {sorted(ALLOWED_CLASSES)}, '
            f'conf_thresh={CONF_THRESH}, min_area={MIN_AREA_PX}px, '
            f'target_lock_frames={TARGET_LOCK_FRAMES}'
        )

    # ─────────────────────────────────────────────────────────────────────────
    def _resolve_model_path(self) -> str:
        """Return the absolute path to yolov8n.pt or the bare filename."""
        candidates = [
            '/workspace/yolov8n.pt',
            os.path.join(os.path.expanduser('~'), 'workspace', 'yolov8n.pt'),
            os.path.join(os.getcwd(), 'yolov8n.pt'),
            os.path.join(os.getcwd(), 'src', 'visionnav_bot', 'yolov8n.pt'),
        ]
        for p in candidates:
            if os.path.isfile(p):
                return p
        # Fallback: let Ultralytics download to its cache
        self.get_logger().warn(
            'yolov8n.pt not found in workspace. '
            'Ultralytics will download it (requires internet).'
        )
        return 'yolov8n.pt'

    # ─────────────────────────────────────────────────────────────────────────
    def image_callback(self, msg: Image):
        self._frame_count += 1

        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        except Exception as e:
            self.get_logger().error(f'Failed to convert image: {e}')
            return

        h, w = cv_image.shape[:2]
        image_center_x = w / 2.0

        # ── Phase 1: YOLO inference ───────────────────────────────────────
        best_box = None
        best_score = 0.0
        best_class = -1
        yolo_found = False

        try:
            results = self.model(cv_image, verbose=False)
        except Exception as e:
            self.get_logger().error(f'YOLO inference failed: {e}')
            results = []

        if len(results) > 0 and len(results[0].boxes) > 0:
            for box in results[0].boxes:
                # Class and confidence
                cls_id = int(box.cls[0].item())
                conf = float(box.conf[0].item())

                if cls_id not in ALLOWED_CLASSES:
                    continue
                if conf < CONF_THRESH:
                    continue

                x1, y1, x2, y2 = box.xyxy[0].tolist()
                area = (x2 - x1) * (y2 - y1)
                if area < MIN_AREA_PX:
                    continue

                # Pick the highest-confidence detection
                if conf > best_score:
                    best_score = conf
                    best_box = [x1, y1, x2, y2]
                    best_class = cls_id
                    yolo_found = True

        # ── Phase 2: Colour fallback (if YOLO failed) ──────────────────────
        fallback = False
        if not yolo_found:
            best_box, best_class = self._colour_fallback(cv_image)
            if best_box is not None:
                fallback = True
                self._fallback_count += 1

        # ── Phase 2.5: Target lock (Phase 1 enhancement) ───────────────────
        # If no detection this frame, use the locked box if available
        if best_box is None and self._lock_frames_remaining > 0:
            best_box = self._locked_box
            best_class = self._locked_class
            self._lock_frames_remaining -= 1
            fallback = True  # Mark as fallback for visualisation
            self.get_logger().debug(
                f'Target lock active: {self._lock_frames_remaining} frames left'
            )

        # If we have a valid detection, update the lock
        if best_box is not None:
            self._locked_box = best_box
            self._locked_class = best_class
            self._lock_frames_remaining = self._lock_max_frames

        # ── Phase 3: Publish offset ────────────────────────────────────────
        if best_box is not None:
            x1, y1, x2, y2 = best_box
            cx = (x1 + x2) / 2.0
            offset = (cx - image_center_x) / image_center_x

            # Draw bounding box and label
            if fallback and self._lock_frames_remaining > 0 and not yolo_found:
                label = f'Person (LOCKED)'
            elif fallback:
                label = f'Person (FALLBACK)'
            else:
                label = f'Person (YOLO) conf={best_score:.2f}'
            colour = (0, 165, 255) if fallback else (0, 255, 0)
            cv2.rectangle(cv_image, (int(x1), int(y1)), (int(x2), int(y2)), colour, 2)
            cv2.putText(cv_image, label, (int(x1), int(y1) - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, colour, 2)

            msg_out = TargetOffset()
            msg_out.header.stamp = self.get_clock().now().to_msg()
            msg_out.header.frame_id = 'camera_link_optical'
            msg_out.offset_x = float(offset)
            
            # PHASE 2 — Distance estimation
            bbox_height = y2 - y1
            msg_out.distance = float(self._estimate_distance(bbox_height))
            
            self.offset_pub.publish(msg_out)

            self._detection_count += 1
            if self._detection_count % 30 == 0:
                src = 'LOCKED' if (fallback and self._lock_frames_remaining > 0 and not yolo_found) else ('FALLBACK' if fallback else 'YOLO')
                self.get_logger().info(
                    f'Person detected #{self._detection_count}: '
                    f'offset={offset:.3f} dist={msg_out.distance:.2f}m source={src} '
                    f'{f"conf={best_score:.2f}" if not fallback else ""}'
                )
        else:
            # Nothing detected — draw a crosshair so the image isn't blank
            cv2.drawMarker(cv_image, (w // 2, h // 2), (0, 0, 255),
                          cv2.MARKER_CROSS, 20, 2)
            cv2.putText(cv_image, 'NO TARGET', (w // 2 - 50, h // 2 + 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        # ── Phase 4: Publish annotated image ──────────────────────────────
        try:
            annotated_msg = self.bridge.cv2_to_imgmsg(cv_image, encoding='bgr8')
            annotated_msg.header = msg.header
            self.annotated_pub.publish(annotated_msg)
        except Exception as e:
            self.get_logger().error(f'Failed to publish annotated image: {e}')

    # ─────────────────────────────────────────────────────────────────────────
    def _estimate_distance(self, bbox_height_px: int) -> float:
        """
        PHASE 2 — Distance estimation from bounding box height.
        
        Uses the pinhole camera model:
            distance = (known_object_height * focal_length) / bbox_height
        
        For the person model in test_world.sdf:
            - Torso height: 1.6 m
            - Head radius: 0.12 m → diameter 0.24 m
            - Total visible height ≈ 1.84 m
        
        Camera focal length in pixels:
            f = (width/2) / tan(FOV/2) = 320 / tan(40°) ≈ 381 px
        """
        PERSON_HEIGHT_METERS = 1.84
        FOCAL_LENGTH_PX = 381.0
        
        if bbox_height_px <= 0:
            return float('inf')
        
        distance = (PERSON_HEIGHT_METERS * FOCAL_LENGTH_PX) / bbox_height_px
        
        # Clamp to reasonable range
        return max(0.1, min(20.0, distance))

    # ─────────────────────────────────────────────────────────────────────────
    def _colour_fallback(self, bgr_image: np.ndarray):
        """
        PHASE 1 — Person-only colour fallback.
        Looks for the largest orange region in the image (person).
        Returns: (bbox, class_id=0) or (None, -1)
        """
        hsv = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2HSV)
        h, w = bgr_image.shape[:2]

        # Orange (person-like) range in HSV
        lower_orange = np.array([5, 80, 80])
        upper_orange = np.array([25, 255, 255])
        mask_orange = cv2.inRange(hsv, lower_orange, upper_orange)

        # Morphological cleanup
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        mask_clean = cv2.morphologyEx(mask_orange, cv2.MORPH_OPEN, kernel)
        mask_clean = cv2.morphologyEx(mask_clean, cv2.MORPH_CLOSE, kernel)

        best_area = 0
        best_bbox = None

        contours, _ = cv2.findContours(mask_clean, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area < MIN_AREA_PX:
                continue
            if area > best_area:
                best_area = area
                x, y, bw, bh = cv2.boundingRect(cnt)
                best_bbox = [x, y, x + bw, y + bh]

        return best_bbox, 0  # class 0 = person


def main(args=None):
    rclpy.init(args=args)
    node = DetectionNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
