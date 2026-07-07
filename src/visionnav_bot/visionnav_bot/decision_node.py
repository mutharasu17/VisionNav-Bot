#!/usr/bin/env python3
"""
VisionNav_Bot Decision Node — PHASE 3: PID Controller
=====================================================

Full PID controller for angular steering with distance-based forward speed,
timeout safety, search mode, and target-lock awareness.

PID Equation:
    angular.z = -(Kp * e + Ki * ∫e dt + Kd * de/dt)
    where e = offset_x (normalized [-1.0, 1.0])

Anti-windup: integral is clamped to ±integral_max when output saturates.

Pipeline:
    /target_offset → PID (steering) + Distance (speed) → /cmd_vel

Distance-based speed mapping (PHASE 2 retained):
    Far    (> 2.5 m)  → 0.25 m/s
    Medium (1.0–2.5 m) → 0.08–0.15 m/s (interpolated)
    Close  (< 1.0 m)  → 0.00 m/s (stop)

Modes:
    TRACKING   : person visible → PID steering + distance-aware forward
    SEARCHING  : person lost > 2.0 s → slow spin in place

PID Parameters:
    Kp = 1.00   (proportional gain — how strongly to react to offset)
    Ki = 0.10   (integral gain — how strongly to correct steady-state error)
    Kd = 0.05   (derivative gain — how strongly to dampen oscillation)
    integral_max = 0.5  (anti-windup clamp on integral term)
    max_angular  = 1.5  rad/s (output saturation)
"""
# pyrefly: ignore [missing-import]
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSDurabilityPolicy, QoSHistoryPolicy
from visionnav_interfaces.msg import TargetOffset
from geometry_msgs.msg import Twist
from std_msgs.msg import Bool


class DecisionNode(Node):
    def __init__(self):
        super().__init__('decision_node')

        # ── QoS ──────────────────────────────────────────────────────────────
        qos = QoSProfile(
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=10,
            reliability=QoSReliabilityPolicy.RELIABLE,
            durability=QoSDurabilityPolicy.VOLATILE,
        )

        self.subscription = self.create_subscription(
            TargetOffset,
            '/target_offset',
            self.offset_callback,
            qos
        )
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)

        # ── PHASE 5: Obstacle avoidance integration ──────────────────────────
        self.create_subscription(Bool, '/obstacle_detected', self.obstacle_callback, 10)
        self.create_subscription(Twist, '/avoidance_cmd_vel', self.avoidance_callback, 10)
        self._obstacle_detected = False
        self._avoidance_cmd = Twist()
        self.Kp = 1.0            # proportional gain
        self.Ki = 0.1            # integral gain
        self.Kd = 0.05           # derivative gain
        self.integral_max = 0.5  # anti-windup clamp
        self.max_angular = 1.5   # rad/s output saturation
        self.centre_thresh = 0.15

        # ── PID state ────────────────────────────────────────────────────────
        self._integral = 0.0
        self._prev_error = 0.0
        self._last_callback_time = None

        # ── PHASE 2: Distance-based speed thresholds ─────────────────────────
        self.far_threshold = 2.5
        self.close_threshold = 1.0
        self.speed_far = 0.25
        self.speed_medium = 0.15
        self.speed_close = 0.00
        self.creep_speed = 0.08

        # ── Timeout / search mode ────────────────────────────────────────────
        self.last_msg_time = None
        self.timeout = 2.0
        self.scan_angular = 0.3  # spin speed in rad/s during search mode
        self.timer = self.create_timer(0.1, self.check_timeout)
        self._mode = 'SEARCHING'

        # ── Diagnostics ──────────────────────────────────────────────────────
        self._msg_count = 0
        self._last_offset = 0.0
        self._last_distance = float('inf')
        self._last_pid_output = 0.0
        self._diag_timer = self.create_timer(5.0, self._log_stats)

        self.get_logger().info(
            'PHASE 3 — PID Controller started. '
            f'Kp={self.Kp} Ki={self.Ki} Kd={self.Kd} '
            f'integral_max=±{self.integral_max} max_angular=±{self.max_angular} rad/s. '
            'Distance speed: far>2.5m→0.25m/s, close<1.0m→0.00m/s. '
            'Modes: TRACKING → SEARCHING (lost > 2.0 s)'
        )

    # ─────────────────────────────────────────────────────────────────────────
    def _compute_pid(self, error: float, dt: float) -> float:
        """
        PHASE 3 — Discrete PID computation with anti-windup.

        Args:
            error: offset_x  [-1.0, 1.0]  (0 = centred, >0 = target right)
            dt:    time since last callback in seconds

        Returns:
            angular.z in rad/s  (negative = turn right, positive = turn left)

        PID equation:
            P = Kp * error
            I = Ki * ∫error dt   (clamped to ±integral_max)
            D = Kd * (error - prev_error) / dt
            output = -(P + I + D)

        Anti-windup: if the output would saturate beyond ±max_angular,
        do NOT accumulate the integral term this frame.
        """
        # Proportional term
        P = self.Kp * error

        # Integral term (with conditional accumulation for anti-windup)
        if abs(self._integral + self.Ki * error * dt) <= self.integral_max:
            self._integral += self.Ki * error * dt
        # else: clamp — do not add more to integral
        I = self._integral

        # Derivative term
        if dt > 0:
            D = self.Kd * (error - self._prev_error) / dt
        else:
            D = 0.0

        # PID output before sign flip
        raw_output = P + I + D

        # Apply sign: positive error → negative angular.z (turn right)
        output = -raw_output

        # Clamp to safety limits
        clamped = max(-self.max_angular, min(self.max_angular, output))

        # If clamped, reset integral for next frame (anti-windup reset)
        if clamped != output:
            self._integral = 0.0

        self._prev_error = error
        self._last_pid_output = clamped

        return clamped

    # ─────────────────────────────────────────────────────────────────────────
    def _compute_linear_speed(self, distance: float) -> float:
        """PHASE 2 — Map estimated distance to forward speed."""
        if distance <= 0 or distance == float('inf'):
            return self.creep_speed
        if distance >= self.far_threshold:
            return self.speed_far
        elif distance <= self.close_threshold:
            return self.speed_close
        else:
            ratio = (distance - self.close_threshold) / (self.far_threshold - self.close_threshold)
            return self.speed_close + ratio * (self.speed_medium - self.speed_close)

    # ─────────────────────────────────────────────────────────────────────────
    def offset_callback(self, msg: TargetOffset):
        """Called every time detection_node publishes a TargetOffset."""
        self._msg_count += 1
        self.last_msg_time = self.get_clock().now()
        self._mode = 'TRACKING'

        offset = msg.offset_x       # [-1.0, 1.0]
        distance = msg.distance     # meters (PHASE 2)
        self._last_offset = offset
        self._last_distance = distance

        # ── Compute dt ─────────────────────────────────────────────────────
        now = self.get_clock().now()
        if self._last_callback_time is not None:
            dt = (now - self._last_callback_time).nanoseconds / 1e9
            # Sanity clamp: if dt is unreasonably large (e.g. after pause), reset
            if dt > 1.0 or dt <= 0:
                dt = 0.05
        else:
            dt = 0.05  # first frame assumption
        self._last_callback_time = now

        # ── PHASE 3: PID steering ──────────────────────────────────────────
        angular_z = self._compute_pid(offset, dt)

        # ── PHASE 2: Distance-based forward speed ──────────────────────────────
        if abs(offset) < self.centre_thresh:
            linear_x = self._compute_linear_speed(distance)
        else:
            linear_x = self.creep_speed

        # ── Publish ──────────────────────────────────────────────────────────
        # PHASE 5: Obstacle override — if obstacle detected, use avoidance cmd
        if self._obstacle_detected:
            twist = self._avoidance_cmd
            self.get_logger().warn(
                f'[AVOIDANCE] Obstacle detected — overriding PID. '
                f'lin={twist.linear.x:.3f} ang={twist.angular.z:.3f}'
            )
        else:
            twist = Twist()
            twist.linear.x = linear_x
            twist.angular.z = angular_z
        self.cmd_pub.publish(twist)

        self.get_logger().debug(
            f'[TRACKING] offset={offset:.3f} dist={distance:.2f}m → '
            f'lin={twist.linear.x:.3f} ang={twist.angular.z:.3f} '
            f'(P={self.Kp*offset:.3f} I={self._integral:.3f} '
            f'D={self.Kd*(offset-self._prev_error)/dt:.3f})'
        )

    # ─────────────────────────────────────────────────────────────────────────
    def obstacle_callback(self, msg: Bool):
        """PHASE 5: Receive obstacle detection status from avoidance node."""
        self._obstacle_detected = msg.data

    def avoidance_callback(self, msg: Twist):
        """PHASE 5: Receive avoidance steering command from avoidance node."""
        self._avoidance_cmd = msg

    # ─────────────────────────────────────────────────────────────────────────
    def check_timeout(self):
        """State machine: TRACKING → SEARCHING when target lost."""
        if self.last_msg_time is None:
            self._publish_search_cmd()
            return

        elapsed = (self.get_clock().now() - self.last_msg_time).nanoseconds / 1e9

        if elapsed > self.timeout and self._mode == 'TRACKING':
            self._mode = 'SEARCHING'
            # Reset PID state when entering search
            self._integral = 0.0
            self._prev_error = 0.0
            self._last_callback_time = None
            self.get_logger().warn(
                f'Person lost ({elapsed:.1f}s). Entering SEARCH mode. '
                f'Spinning at {self.scan_angular:.2f} rad/s.'
            )

        if self._mode == 'SEARCHING':
            self._publish_search_cmd()

    # ─────────────────────────────────────────────────────────────────────────
    def _publish_search_cmd(self):
        """Publish a slow counter-clockwise spin command."""
        twist = Twist()
        twist.linear.x = 0.0
        twist.angular.z = self.scan_angular
        self.cmd_pub.publish(twist)

    # ─────────────────────────────────────────────────────────────────────────
    def _log_stats(self):
        """Periodic diagnostics."""
        mode_str = self._mode
        dist_str = f'{self._last_distance:.2f}m' if self._last_distance != float('inf') else 'N/A'
        obstacle_str = 'AVOIDING' if self._obstacle_detected else 'CLEAR'
        self.get_logger().info(
            f'[DecisionNode] Mode={mode_str} | '
            f'Messages in last 5 s: {self._msg_count} | '
            f'Last offset: {self._last_offset:.3f} | '
            f'Last distance: {dist_str} | '
            f'PID output: {self._last_pid_output:.3f} rad/s | '
            f'Obstacle: {obstacle_str}'
        )
        self._msg_count = 0


def main(args=None):
    rclpy.init(args=args)
    node = DecisionNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
