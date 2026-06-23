#!/usr/bin/env python3
"""
VisionNav_Bot Visualization Node — PHASE 4: RViz Markers
==========================================================

Publishes visualization markers for RViz based on /target_offset messages.

Markers published:
    /target_marker      (visualization_msgs/Marker) — sphere at estimated 3D position
    /robot_path_marker  (visualization_msgs/Marker) — line strip showing odometry trail

Topics:
    Subscribers:
        /target_offset  (visionnav_interfaces/TargetOffset)
        /odom           (nav_msgs/Odometry)
    Publishers:
        /target_marker  (visualization_msgs/Marker)
        /robot_path     (visualization_msgs/Marker) — odometry trail
"""
# pyrefly: ignore [missing-import]
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSDurabilityPolicy, QoSHistoryPolicy
from visionnav_interfaces.msg import TargetOffset
from nav_msgs.msg import Odometry
from visualization_msgs.msg import Marker
from geometry_msgs.msg import Point
import math


class VisualizationNode(Node):
    def __init__(self):
        super().__init__('visualization_node')

        # Camera horizontal FOV from URDF (1.3962634 rad ≈ 80°)
        self.hfov = 1.3962634
        self.hfov_half = self.hfov / 2.0

        # Marker publisher
        self.marker_pub = self.create_publisher(Marker, '/target_marker', 10)
        self.path_pub = self.create_publisher(Marker, '/robot_path', 10)

        # Subscribe to target_offset
        self.create_subscription(
            TargetOffset,
            '/target_offset',
            self.target_callback,
            10
        )

        # Subscribe to odometry for path trail
        self.create_subscription(
            Odometry,
            '/odom',
            self.odom_callback,
            10
        )

        # Path trail state
        self._path_points = []
        self._max_path_length = 500
        self._path_counter = 0
        self._path_skip = 5  # add point every 5 odometry messages

        self.get_logger().info(
            'PHASE 4 — VisualizationNode started. '
            'Publishing /target_marker and /robot_path for RViz.'
        )

    # ─────────────────────────────────────────────────────────────────────────
    def target_callback(self, msg: TargetOffset):
        """Convert offset_x + distance to a 3D marker in camera_link_optical frame."""
        offset = msg.offset_x
        distance = msg.distance

        if distance <= 0 or distance == float('inf'):
            return

        # Camera optical frame: z=forward, x=right, y=down
        # Horizontal angle from center: offset_x * HFOV/2
        angle = offset * self.hfov_half
        x = distance * math.tan(angle)   # rightward from camera center
        z = distance                      # forward from camera
        y = 0.0                           # assume same height as camera

        marker = Marker()
        marker.header.stamp = self.get_clock().now().to_msg()
        marker.header.frame_id = 'camera_link_optical'
        marker.ns = 'target'
        marker.id = 0
        marker.type = Marker.SPHERE
        marker.action = Marker.ADD

        marker.pose.position.x = x
        marker.pose.position.y = y
        marker.pose.position.z = z
        marker.pose.orientation.w = 1.0

        # Scale: sphere size proportional to distance (smaller when far)
        scale = max(0.1, min(0.5, 0.3 * distance / 2.0))
        marker.scale.x = scale
        marker.scale.y = scale
        marker.scale.z = scale

        # Colour: green when centred, orange when off-centre, red when lost
        if abs(offset) < 0.15:
            marker.color.r = 0.0
            marker.color.g = 1.0
            marker.color.b = 0.0
        else:
            marker.color.r = 1.0
            marker.color.g = 0.65
            marker.color.b = 0.0
        marker.color.a = 0.8

        marker.lifetime.sec = 1  # marker disappears after 1 second if not refreshed
        self.marker_pub.publish(marker)

    # ─────────────────────────────────────────────────────────────────────────
    def odom_callback(self, msg: Odometry):
        """Accumulate odometry positions into a line-strip trail."""
        self._path_counter += 1
        if self._path_counter % self._path_skip != 0:
            return

        pos = msg.pose.pose.position
        self._path_points.append(Point(x=pos.x, y=pos.y, z=pos.z))

        if len(self._path_points) > self._max_path_length:
            self._path_points.pop(0)

        path_marker = Marker()
        path_marker.header.stamp = self.get_clock().now().to_msg()
        path_marker.header.frame_id = 'odom'
        path_marker.ns = 'path'
        path_marker.id = 0
        path_marker.type = Marker.LINE_STRIP
        path_marker.action = Marker.ADD
        path_marker.scale.x = 0.02  # line width
        path_marker.color.r = 0.0
        path_marker.color.g = 0.5
        path_marker.color.b = 1.0
        path_marker.color.a = 0.8
        path_marker.points = self._path_points.copy()

        self.path_pub.publish(path_marker)


def main(args=None):
    rclpy.init(args=args)
    node = VisualizationNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
