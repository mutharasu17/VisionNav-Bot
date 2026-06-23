#!/bin/bash
# Phase 0 Validation Script for VisionNav_Bot
# Runs inside the Docker container

set -e

cd /workspace
source /opt/ros/jazzy/setup.bash
source install/setup.bash

echo "=========================================="
echo "PHASE 0: BASELINE VALIDATION"
echo "=========================================="
echo ""

# 1. Verify workspace build
echo "[1/12] Verifying workspace build..."
if [ ! -f "install/setup.bash" ]; then
    echo "  FAIL: install/setup.bash not found"
    exit 1
fi
if [ ! -L "install/visionnav_bot/share/visionnav_bot/worlds/test_world.sdf" ]; then
    echo "  FAIL: test_world.sdf not in install space"
    exit 1
fi
echo "  PASS: Workspace built and install space valid"

# 2. Launch simulation in background
echo "[2/12] Launching simulation..."
ros2 launch visionnav_bot spawn_robot.launch.py > /tmp/phase0_launch.log 2>&1 &
LAUNCH_PID=$!
echo "  Launch PID: $LAUNCH_PID"

# 3. Wait for Gazebo to initialize
echo "[3/12] Waiting 35s for Gazebo to initialize..."
sleep 35

# 4. Check if Gazebo is still running
echo "[4/12] Checking if Gazebo is alive..."
if ! kill -0 $LAUNCH_PID 2>/dev/null; then
    echo "  FAIL: Gazebo crashed during launch"
    echo "  Last 20 lines of log:"
    tail -20 /tmp/phase0_launch.log
    exit 1
fi
echo "  PASS: Gazebo is running"

# 5. Check nodes
echo "[5/12] Checking ROS nodes..."
NODES=$(ros2 node list 2>/dev/null || true)
if echo "$NODES" | grep -q "detection_node"; then
    echo "  PASS: detection_node running"
else
    echo "  FAIL: detection_node not found"
    echo "  Nodes found: $NODES"
fi

if echo "$NODES" | grep -q "decision_node"; then
    echo "  PASS: decision_node running"
else
    echo "  FAIL: decision_node not found"
fi

if echo "$NODES" | grep -q "robot_state_publisher"; then
    echo "  PASS: robot_state_publisher running"
else
    echo "  FAIL: robot_state_publisher not found"
fi

# 6. Check topics
echo "[6/12] Checking ROS topics..."
TOPICS=$(ros2 topic list 2>/dev/null || true)

if echo "$TOPICS" | grep -q "/camera/image_raw"; then
    echo "  PASS: /camera/image_raw topic exists"
else
    echo "  FAIL: /camera/image_raw missing"
fi

if echo "$TOPICS" | grep -q "/camera/image_annotated"; then
    echo "  PASS: /camera/image_annotated topic exists"
else
    echo "  FAIL: /camera/image_annotated missing"
fi

if echo "$TOPICS" | grep -q "/target_offset"; then
    echo "  PASS: /target_offset topic exists"
else
    echo "  FAIL: /target_offset missing"
fi

if echo "$TOPICS" | grep -q "/cmd_vel"; then
    echo "  PASS: /cmd_vel topic exists"
else
    echo "  FAIL: /cmd_vel missing"
fi

# 7. Check camera frequency
echo "[7/12] Checking camera frequency..."
CAM_HZ=$(timeout 4 ros2 topic hz /camera/image_raw 2>&1 | grep "average rate" | awk '{print $4}' || echo "0")
if [ "$CAM_HZ" = "0" ] || [ -z "$CAM_HZ" ]; then
    echo "  FAIL: /camera/image_raw not publishing"
else
    echo "  PASS: /camera/image_raw @ ${CAM_HZ} Hz"
fi

# 8. Check annotated image frequency
echo "[8/12] Checking annotated image frequency..."
ANN_HZ=$(timeout 6 ros2 topic hz /camera/image_annotated 2>&1 | grep "average rate" | awk '{print $4}' || echo "0")
if [ "$ANN_HZ" = "0" ] || [ -z "$ANN_HZ" ]; then
    echo "  WARN: /camera/image_annotated not publishing (YOLO may not have started yet)"
else
    echo "  PASS: /camera/image_annotated @ ${ANN_HZ} Hz"
fi

# 9. Check target_offset
echo "[9/12] Checking /target_offset..."
OFFSET=$(timeout 5 ros2 topic echo /target_offset --once 2>/dev/null | grep "offset_x" | awk '{print $2}' || echo "NONE")
if [ "$OFFSET" = "NONE" ] || [ -z "$OFFSET" ]; then
    echo "  FAIL: /target_offset not publishing"
else
    echo "  PASS: /target_offset = $OFFSET"
fi

# 10. Check cmd_vel
echo "[10/12] Checking /cmd_vel..."
CMD_LIN=$(timeout 5 ros2 topic echo /cmd_vel --once 2>/dev/null | grep "linear:" -A1 | grep "x:" | awk '{print $2}' || echo "NONE")
CMD_ANG=$(timeout 5 ros2 topic echo /cmd_vel --once 2>/dev/null | grep "angular:" -A1 | grep "z:" | awk '{print $2}' || echo "NONE")
if [ "$CMD_LIN" = "NONE" ] || [ -z "$CMD_LIN" ]; then
    echo "  FAIL: /cmd_vel not publishing"
else
    echo "  PASS: /cmd_vel linear.x=$CMD_LIN angular.z=$CMD_ANG"
fi

# 11. Check Gazebo topics
echo "[11/12] Checking Gazebo topics..."
GZ_TOPICS=$(gz topic -l 2>/dev/null || true)
if echo "$GZ_TOPICS" | grep -q "/camera/image_raw"; then
    echo "  PASS: Gazebo /camera/image_raw topic exists"
else
    echo "  FAIL: Gazebo camera topic missing"
fi

# 12. Summary
echo ""
echo "=========================================="
echo "PHASE 0 VALIDATION SUMMARY"
echo "=========================================="
echo ""

# Kill the launch
echo "Cleaning up..."
kill $LAUNCH_PID 2>/dev/null || true
pkill -f "gz sim" 2>/dev/null || true
pkill -f "parameter_bridge" 2>/dev/null || true
pkill -f "detection_node" 2>/dev/null || true
pkill -f "decision_node" 2>/dev/null || true
pkill -f "robot_state_publisher" 2>/dev/null || true
sleep 2

echo ""
echo "Log file: /tmp/phase0_launch.log"
echo ""
echo "PHASE 0 COMPLETE"
