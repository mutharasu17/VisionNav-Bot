# VisionNav_Bot

**AI-Powered Autonomous Mobile Robot**

> ROS2 Jazzy | Gazebo Harmonic | YOLOv8 | SLAM | Navigation2

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Features](#features)
3. [System Architecture](#system-architecture)
4. [Project Structure](#project-structure)
5. [Prerequisites](#prerequisites)
6. [Installation](#installation)
7. [Building the Workspace](#building-the-workspace)
8. [Running the Simulation](#running-the-simulation)
9. [Topic Reference](#topic-reference)
10. [Node Reference](#node-reference)
11. [Testing Guide](#testing-guide)
12. [Troubleshooting](#troubleshooting)
13. [Future Enhancements](#future-enhancements)
14. [References](#references)

---

## Project Overview

VisionNav_Bot is an autonomous mobile robot that uses computer vision (YOLOv8) for person detection, a PID controller for smooth steering, distance estimation for adaptive speed control, LiDAR for obstacle avoidance, SLAM for real-time mapping, and Navigation2 for autonomous path planning. All components run inside a Docker container with Gazebo Harmonic simulation and ROS2 Jazzy.

### The Pipeline

```
Gazebo World (person, bottle, chair, table, walls)
    ↓
Camera Sensor (640×480 @ 30 Hz) + LiDAR (270° @ 10 Hz)
    ↓
ros_gz_bridge (/camera/image_raw, /scan, /odom, /tf, /cmd_vel)
    ↓
detection_node (YOLOv8n + colour fallback)
    → /target_offset (offset_x, distance)
    → /camera/image_annotated (bounding box overlay)
    ↓
obstacle_avoidance_node (LiDAR sector analysis)
    → /obstacle_detected (Bool)
    → /avoidance_cmd_vel (Twist)
    ↓
decision_node (PID steering + distance-based speed)
    → /cmd_vel (Twist with obstacle override)
    ↓
Gazebo Diff Drive → Robot Movement
    ↓
slam_toolbox (/scan → /map occupancy grid)
    ↓
Navigation2 (AMCL + planner + controller + BT navigator)
    → /plan (global path), /local_plan (local path)
    ↓
visualization_node (/target_marker + /robot_path)
    ↓
RViz2 (RobotModel, Camera, LaserScan, Map, Path, TF, Odometry)
```

---

## Features

| Feature | Technology | Phase |
|---------|----------|-------|
| Person Detection | YOLOv8n COCO (class 0) + HSV colour fallback | 1 |
| Distance Estimation | Pinhole camera model (bbox height → metres) | 2 |
| Smooth Steering | PID controller (Kp=1.0, Ki=0.1, Kd=0.05) | 3 |
| RViz Visualization | RobotModel, TF, Camera, Markers, Path | 4 |
| Obstacle Avoidance | 2D LiDAR (270° FOV, 10 m range) + sector analysis | 5 |
| SLAM Mapping | slam_toolbox (online synchronous, 0.05 m resolution) | 6 |
| Autonomous Navigation | Navigation2 (AMCL, DWB, Navfn, BT Navigator) | 7 |

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         Gazebo Harmonic Simulation                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌────────────────────────┐  │
│  │  World   │  │  Robot   │  │  Camera  │  │  LiDAR (270°/10m)     │  │
│  │          │  │ (URDF)   │  │(640×480) │  │ (360 samples)         │  │
│  └──────────┘  └──────────┘  └──────────┘  └────────────────────────┘  │
│                              │                                          │
│                              │ Diff Drive Plugin                        │
│                              │ (odom, tf, cmd_vel)                     │
└──────────────────────────────┼──────────────────────────────────────────┘
                               │
┌──────────────────────────────┼──────────────────────────────────────────┐
│                     ROS2 Jazzy / ros_gz_bridge                           │
│  /camera/image_raw  /scan  /odom  /tf  /tf_static  /cmd_vel  /clock   │
└──────────────────────────────┼──────────────────────────────────────────┘
                               │
┌──────────────────────────────┼──────────────────────────────────────────┐
│                        AI Perception Layer                               │
│  ┌──────────────────┐      ┌──────────────────┐                       │
│  │  detection_node  │      │obstacle_avoidance│                       │
│  │  YOLOv8n + HSV   │      │  LiDAR sector    │                       │
│  │  person-only     │      │  analysis        │                       │
│  └────────┬─────────┘      └────────┬─────────┘                       │
│           │ /target_offset           │ /obstacle_detected               │
│           │ (offset_x, distance)    │ /avoidance_cmd_vel              │
│           └──────────────────────────────────────────────────────────┘│
│                               │                                         │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                    Decision Layer (decision_node)                │  │
│  │  PID steering (Kp=1.0, Ki=0.1, Kd=0.05)                         │  │
│  │  Distance-based speed (far→0.25m/s, close→0m/s)               │  │
│  │  Obstacle override (stop + turn away)                          │  │
│  │  Search mode (spin when person lost)                           │  │
│  └────────────────────────────────────┬──────────────────────────────┘  │
│                                       │ /cmd_vel                      │
│  ┌────────────────────────────────────┴──────────────────────────┐  │
│  │                    Mapping & Navigation Layer                   │  │
│  │  slam_toolbox  →  /map (occupancy grid)                        │  │
│  │  Navigation2   →  /plan (global), /local_plan (local)          │  │
│  │  AMCL          →  /amcl_pose (localization)                   │  │
│  └────────────────────────────────────────────────────────────────┘  │
│                                                                       │
│  ┌──────────────────────────────────────────────────────────────────┐│
│  │                    Visualization Layer                           ││
│  │  visualization_node → /target_marker + /robot_path                ││
│  │  RViz2 → RobotModel, Camera, LaserScan, Map, Path, TF, Odometry ││
│  └──────────────────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────────────┘
```

---

## Project Structure

```
VisionNav_Bot/
│
├── src/
│   ├── visionnav_bot/
│   │   ├── visionnav_bot/
│   │   │   ├── detection_node.py          # YOLOv8 + colour fallback
│   │   │   ├── decision_node.py           # PID + distance + obstacle
│   │   │   ├── obstacle_avoidance_node.py # LiDAR sector analysis
│   │   │   ├── visualization_node.py      # RViz markers + path
│   │   │   └── fastapi_bridge.py          # Web dashboard (optional)
│   │   ├── launch/
│   │   │   ├── spawn_robot.launch.py      # Full system launch
│   │   │   ├── rviz.launch.py             # RViz only
│   │   │   ├── slam.launch.py             # SLAM only
│   │   │   └── nav2.launch.py             # Navigation2 only
│   │   ├── config/
│   │   │   ├── visionnav.rviz             # RViz configuration (12 displays)
│   │   │   ├── slam_toolbox.yaml          # SLAM parameters
│   │   │   └── nav2_params.yaml           # Nav2 parameters
│   │   ├── urdf/
│   │   │   └── visionnav_bot.urdf         # Robot + camera + LiDAR
│   │   ├── worlds/
│   │   │   └── test_world.sdf             # Gazebo world with objects
│   │   ├── setup.py
│   │   └── package.xml
│   │
│   └── visionnav_interfaces/
│       ├── msg/
│       │   └── TargetOffset.msg           # offset_x, distance
│       ├── CMakeLists.txt
│       └── package.xml
│
├── backups/                               # Pre-phase backups
│   ├── phase5_pre/
│   └── phase6_pre/
│
├── AUDIT_REPORT.md
├── PROJECT_REPORT.md
├── PPT_OUTLINE.md
├── ARCHITECTURE.md
└── README.md
```

---

## Prerequisites

### Docker Environment (Recommended)

```bash
# Image: osrf/ros:jazzy-desktop
# Container: visionnav_env
# Port: 8000 (FastAPI dashboard, optional)
```

### Host System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| CPU | 4 cores | 8+ cores |
| RAM | 8 GB | 16 GB |
| GPU | Optional (CPU inference works) | NVIDIA with CUDA |
| Disk | 20 GB | 50 GB |
| OS | Ubuntu 22.04 | Ubuntu 24.04 |

---

## Installation

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd VisionNav_Bot
```

### Step 2: Start Docker Container

```bash
docker run -it --name visionnav_env \
  -p 8000:8000 \
  -v $(pwd):/workspace \
  osrf/ros:jazzy-desktop
```

### Step 3: Install Dependencies (Inside Container)

```bash
# ROS2 Jazzy (already in base image)

# Gazebo Harmonic plugins
apt update && apt install -y \
  ros-jazzy-ros-gz \
  ros-jazzy-ros-gz-bridge \
  ros-jazzy-ros-gz-sim \
  ros-jazzy-robot-state-publisher

# YOLOv8 dependencies
pip install ultralytics opencv-python

# slam_toolbox (Phase 6)
apt install -y ros-jazzy-slam-toolbox

# Navigation2 (Phase 7)
apt install -y ros-jazzy-navigation2 ros-jazzy-nav2-bringup

# RViz2 (Phase 4)
apt install -y ros-jazzy-rviz2
```

---

## Building the Workspace

```bash
cd /workspace
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install --packages-select visionnav_interfaces visionnav_bot
source install/setup.bash
```

### Verification

```bash
# Check packages are built
ros2 pkg list | grep visionnav
# Expected: visionnav_bot, visionnav_interfaces

# Check entry points
ros2 run visionnav_bot detection_node --help
ros2 run visionnav_bot decision_node --help
ros2 run visionnav_bot obstacle_avoidance_node --help
ros2 run visionnav_bot visualization_node --help
```

---

## Running the Simulation

### Full System (All Phases)

```bash
cd /workspace
source install/setup.bash
ros2 launch visionnav_bot spawn_robot.launch.py rviz:=true
```

### Individual Components

```bash
# RViz only
ros2 launch visionnav_bot rviz.launch.py

# SLAM only (connect to existing simulation)
ros2 launch visionnav_bot slam.launch.py

# Navigation2 only (connect to existing simulation)
ros2 launch visionnav_bot nav2.launch.py
```

### Interactive Commands (New Terminal)

```bash
# Check all nodes
ros2 node list

# Check all topics
ros2 topic list

# Monitor key topics
ros2 topic echo /target_offset
ros2 topic echo /cmd_vel
ros2 topic echo /obstacle_detected
ros2 topic echo /scan

# Monitor frequencies
ros2 topic hz /camera/image_raw
ros2 topic hz /camera/image_annotated
ros2 topic hz /scan

# Send navigation goal (Phase 7)
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose \
  "{pose: {header: {frame_id: 'map'}, pose: {position: {x: 2.0, y: 0.0, z: 0.0}, orientation: {w: 1.0}}}}"

# Save SLAM map (Phase 6)
ros2 service call /slam_toolbox/save_map slam_toolbox/srv/SaveMap \
  "{name: {data: '/workspace/map/my_map'}}"
```

---

## Topic Reference

### Subscribed Topics

| Topic | Type | Subscriber | Description |
|-------|------|------------|-------------|
| `/camera/image_raw` | `sensor_msgs/Image` | detection_node | Camera feed from Gazebo |
| `/scan` | `sensor_msgs/LaserScan` | obstacle_avoidance_node, slam_toolbox, Nav2 | LiDAR scan data |
| `/odom` | `nav_msgs/Odometry` | visualization_node, Nav2 | Wheel odometry |
| `/tf` | `tf2_msgs/TFMessage` | RViz, Nav2, visualization_node | Transform tree |
| `/target_offset` | `visionnav_interfaces/TargetOffset` | decision_node | Person offset + distance |
| `/obstacle_detected` | `std_msgs/Bool` | decision_node | Obstacle status |
| `/avoidance_cmd_vel` | `geometry_msgs/Twist` | decision_node | Avoidance steering |

### Published Topics

| Topic | Type | Publisher | Description |
|-------|------|-----------|-------------|
| `/target_offset` | `visionnav_interfaces/TargetOffset` | detection_node | offset_x [-1,1], distance [m] |
| `/camera/image_annotated` | `sensor_msgs/Image` | detection_node | YOLO bounding box overlay |
| `/cmd_vel` | `geometry_msgs/Twist` | decision_node | Velocity command to Gazebo |
| `/obstacle_detected` | `std_msgs/Bool` | obstacle_avoidance_node | True if obstacle < 0.8m |
| `/avoidance_cmd_vel` | `geometry_msgs/Twist` | obstacle_avoidance_node | Turn away command |
| `/target_marker` | `visualization_msgs/Marker` | visualization_node | 3D sphere at person position |
| `/robot_path` | `visualization_msgs/Marker` | visualization_node | Odometry trail line strip |
| `/map` | `nav_msgs/OccupancyGrid` | slam_toolbox | Occupancy grid map |
| `/plan` | `nav_msgs/Path` | Nav2 planner | Global path to goal |
| `/local_plan` | `nav_msgs/Path` | Nav2 controller | Local DWB trajectory |

---

## Node Reference

| Node | Package | Phase | Function |
|------|---------|-------|----------|
| `robot_state_publisher` | `robot_state_publisher` | — | Publishes TF from URDF |
| `ros_gz_bridge` | `ros_gz_bridge` | — | Bridges Gazebo ↔ ROS2 topics |
| `detection_node` | `visionnav_bot` | 1 | YOLOv8 person detection |
| `decision_node` | `visionnav_bot` | 2,3,5 | PID steering + distance speed + obstacle override |
| `obstacle_avoidance_node` | `visionnav_bot` | 5 | LiDAR sector analysis |
| `visualization_node` | `visionnav_bot` | 4 | RViz markers + path trail |
| `slam_toolbox` | `slam_toolbox` | 6 | Online SLAM mapping |
| `nav2` nodes | `navigation2` | 7 | AMCL, planner, controller, BT navigator |
| `rviz2` | `rviz2` | 4 | 3D visualization |

---

## Testing Guide

### Phase 0: Baseline

```bash
ros2 topic hz /camera/image_raw
# Expected: 7–9 Hz
```

### Phase 1: Person Detection

```bash
ros2 topic echo /target_offset
# Expected: offset_x between -1.0 and 1.0 when person is visible
```

### Phase 2: Distance Estimation

```bash
ros2 topic echo /target_offset
# Expected: distance in metres (e.g., 1.52)
```

### Phase 3: PID Controller

```bash
ros2 topic echo /cmd_vel
# Expected: angular.z changes smoothly, not jerky
```

### Phase 4: RViz

```bash
ros2 launch visionnav_bot spawn_robot.launch.py rviz:=true
# Verify: RobotModel, Camera, Target Marker, Robot Path all visible
```

### Phase 5: Obstacle Avoidance

```bash
ros2 topic echo /obstacle_detected
# Place an obstacle in front of robot → True
# Remove obstacle → False
```

### Phase 6: SLAM

```bash
ros2 topic echo /map_metadata
# Drive robot around → /map should update
```

### Phase 7: Navigation2

```bash
# Send goal via RViz "Set Goal" tool or CLI
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose \
  "{pose: {header: {frame_id: 'map'}, pose: {position: {x: 2.0, y: 0.0, z: 0.0}, orientation: {w: 1.0}}}}"
```

---

## Troubleshooting

| Problem | Cause | Solution |
|---------|-------|----------|
| Gazebo crashes with `OGRE EXCEPTION` | Duplicate Sensors plugin | Sensors system removed from URDF (fixed in Phase 5) |
| No `/target_offset` output | YOLO can't detect synthetic primitives | Colour fallback (HSV orange detection) kicks in automatically |
| Robot doesn't move | Wheels not touching ground | Spawn height set to -z 0.15 (fixed in Phase 3) |
| `/camera/image_annotated` too slow | YOLO inference takes time | Expected: 1–2 Hz on CPU; use GPU for real-time |
| Decision node not receiving offset | QoS mismatch | Both nodes use RELIABLE/VOLATILE (fixed) |
| Robot oscillates | PID gains too high | Reduce Kp, increase Kd |
| Robot sits idle when target lost | Timeout too long | Default: 2.0 s → robot enters search mode |
| SLAM not publishing map | slam_toolbox not installed | `apt install ros-jazzy-slam-toolbox` |
| Nav2 nodes not starting | navigation2 not installed | `apt install ros-jazzy-navigation2` |
| `/scan` topic empty | LiDAR bridge missing | Bridge: `/scan@sensor_msgs/LaserScan[gz.msgs.LaserScan` |

---

## Future Enhancements

1. **Real Hardware Deployment**: Raspberry Pi 4 + RPLiDAR + PiCamera
2. **Custom YOLO Training**: Fine-tune on synthetic Gazebo images
3. **Multi-Object Tracking**: Track multiple people simultaneously
4. **Voice Commands**: "Follow me" / "Stop" integration
5. **3D LiDAR**: Replace 2D with Intel RealSense L515
6. **Deep Reinforcement Learning**: Learn navigation policies end-to-end
7. **Cloud Integration**: Upload maps to cloud, remote monitoring
8. **Swarm Robotics**: Multiple robots sharing map data

---

## References

1. ROS2 Documentation: https://docs.ros.org/en/jazzy/
2. Gazebo Harmonic: https://gazebosim.org/docs/harmonic/
3. YOLOv8: https://docs.ultralytics.com/
4. Navigation2: https://navigation.ros.org/
5. slam_toolbox: https://github.com/SteveMacenski/slam_toolbox
6. Docker ROS Images: https://hub.docker.com/r/osrf/ros
7. OpenCV: https://docs.opencv.org/
8. PID Controller: https://en.wikipedia.org/wiki/PID_controller

---

## License

MIT License — See `LICENSE` file for details.

## Author

VisionNav_Bot Project Team

## Acknowledgements

- Open Source Robotics Foundation (OSRF) for ROS2 and Gazebo
- Ultralytics for YOLOv8
- Steve Macenski for slam_toolbox and Navigation2
- Moonshot AI for Kimi Work development environment
