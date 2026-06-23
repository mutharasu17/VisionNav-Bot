#!/usr/bin/env python3
"""
VisionNav_Bot Obstacle Avoidance Node — PHASE 5: LiDAR-Based Safety
====================================================================

Subscribes to /scan (LaserScan) and publishes obstacle detection status
and avoidance steering commands.

Logic:
    1. Divide LiDAR scan into three sectors:
       - LEFT  : -90° to -30°  (robot's left side)
       - FRONT : -30° to +30°  (robot's forward direction)
       - RIGHT : +30° to +90°  (robot's right side)
    2. For each sector, find the minimum distance reading.
    3. If FRONT min distance < safety_distance:
       → OBSTACLE DETECTED
       → Publish /obstacle_detected = True
       → Publish /avoidance_cmd_vel with turn away from obstacle
    4. If obstacle is closer on LEFT, turn RIGHT; if closer on RIGHT, turn LEFT.

Topics:
    Subscribers:
        /scan (sensor_msgs/LaserScan)
    Publishers:
        /obstacle_detected (std_msgs/Bool)
        /avoidance_cmd_vel (geometry_msgs/Twist)
"""
# pyrefly: ignore [missing-import]
import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Bool
from geometry_msgs.msg import Twist


class ObstacleAvoidanceNode(Node):
    def __init__(self):
        super().__init__('obstacle_avoidance_node')

        # ── Parameters ───────────────────────────────────────────────────────
        self.safety_distance = 0.8      # meters: stop if obstacle closer than this
        self.avoidance_turn_speed = 0.5  # rad/s: how fast to turn away
        self.scan_angle_window = 30.0    # degrees: front sector half-width

        # ── Subscribers ──────────────────────────────────────────────────────
        self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)

        # ── Publishers ───────────────────────────────────────────────────────
        self.obstacle_pub = self.create_publisher(Bool, '/obstacle_detected', 10)
        self.avoidance_pub = self.create_publisher(Twist, '/avoidance_cmd_vel', 10)

        self.get_logger().info(
            'PHASE 5 — ObstacleAvoidanceNode started. '
            f'safety_distance={self.safety_distance}m, '
            f'avoidance_turn_speed={self.avoidance_turn_speed}rad/s, '
            f'front_sector=±{self.scan_angle_window}°'
        )

    # ─────────────────────────────────────────────────────────────────────────
    def scan_callback(self, msg: LaserScan):
        """
        Analyze LaserScan and decide if obstacle is in front sector.
        """
        ranges = msg.ranges
        angle_min = msg.angle_min
        angle_max = msg.angle_max
        angle_increment = msg.angle_increment
        num_readings = len(ranges)

        if num_readings == 0:
            return

        # Convert sector angles to indices
        # angle_min is the angle of the first range reading
        # For a 270° lidar: min_angle = -135° (-2.356 rad), max_angle = +135° (2.356 rad)
        front_deg = math.radians(self.scan_angle_window)
        left_start_deg = math.radians(90.0)
        left_end_deg = math.radians(30.0)
        right_start_deg = math.radians(30.0)
        right_end_deg = math.radians(90.0)

        def angle_to_idx(angle_rad):
            idx = int((angle_rad - angle_min) / angle_increment)
            return max(0, min(num_readings - 1, idx))

        # Front sector indices: -front_deg to +front_deg
        front_start_idx = angle_to_idx(-front_deg)
        front_end_idx = angle_to_idx(front_deg)

        # Left sector indices: -90° to -30°
        left_start_idx = angle_to_idx(-left_start_deg)
        left_end_idx = angle_to_idx(-left_end_deg)

        # Right sector indices: +30° to +90°
        right_start_idx = angle_to_idx(right_start_deg)
        right_end_idx = angle_to_idx(right_end_deg)

        # Find minimum distance in each sector (filter out inf/NaN)
        def min_valid(sub_ranges):
            valid = [r for r in sub_ranges if 0.05 < r < float('inf')]
            return min(valid) if valid else float('inf')

        front_min = min_valid(ranges[front_start_idx:front_end_idx + 1])
        left_min = min_valid(ranges[left_start_idx:left_end_idx + 1])
        right_min = min_valid(ranges[right_start_idx:right_end_idx + 1])

        # ── Obstacle detection logic ───────────────────────────────────────
        obstacle_detected = front_min < self.safety_distance

        obstacle_msg = Bool()
        obstacle_msg.data = obstacle_detected
        self.obstacle_pub.publish(obstacle_msg)

        if obstacle_detected:
            # Determine which side has more space
            # Turn toward the side with larger distance
            if left_min >= right_min:
                turn_direction = 1.0   # turn LEFT (counter-clockwise)
            else:
                turn_direction = -1.0  # turn RIGHT (clockwise)

            twist = Twist()
            twist.linear.x = 0.0   # stop forward motion
            twist.angular.z = turn_direction * self.avoidance_turn_speed
            self.avoidance_pub.publish(twist)

            self.get_logger().warn(
                f'OBSTACLE DETECTED: front={front_min:.2f}m, '
                f'left={left_min:.2f}m, right={right_min:.2f}m → '
                f'turning {"LEFT" if turn_direction > 0 else "RIGHT"}'
            )
        else:
            # Publish zero velocity so decision_node knows obstacle is clear
            twist = Twist()
            self.avoidance_pub.publish(twist)


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidanceNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
