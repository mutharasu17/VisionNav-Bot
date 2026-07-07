# VisionNav_Bot 🤖🎥📡

**An AI-Powered Autonomous Mobile Robot (AMR) with Real-Time Object Tracking, Obstacle Avoidance, SLAM Mapping, and Navigation2**

[![ROS2 Jazzy](https://img.shields.io/badge/ROS2-Jazzy%20Jalisco-blue?style=flat-square&logo=ros)](https://docs.ros.org/en/jazzy/)
[![Gazebo Harmonic](https://img.shields.io/badge/Gazebo-Harmonic-orange?style=flat-square&logo=gazebo)](https://gazebosim.org/docs/harmonic/)
[![YOLOv8](https://img.shields.io/badge/YOLO-v8n-green?style=flat-square&logo=ultralytics)](https://docs.ultralytics.com/)
[![SLAM Toolbox](https://img.shields.io/badge/SLAM-Toolbox-brightgreen?style=flat-square)](https://github.com/SteveMacenski/slam_toolbox)
[![Navigation2](https://img.shields.io/badge/Navigation-Nav2-red?style=flat-square)](https://navigation.ros.org/)
[![FastAPI HUD](https://img.shields.io/badge/Web_HUD-FastAPI%20%2F%20WebSockets-teal?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com/)

---

## 📖 Table of Contents

1. [Project Overview](#-project-overview)
2. [Key Features & Development Phases](#-key-features--development-phases)
3. [System Architecture](#-system-architecture)
4. [Project Structure](#-project-structure)
5. [Prerequisites & Setup](#-prerequisites--setup)
6. [Building the Workspace](#-building-the-workspace)
7. [Running the Simulation](#-running-the-simulation)
8. [FastAPI Web HUD Dashboard](#-fastapi-web-hud-dashboard)
9. [Topic & Node Reference](#-topic--node-reference)
10. [Parameter Configurations](#-parameter-configurations)
11. [Testing & Validation Checklist](#-testing--validation-checklist)
12. [Troubleshooting Guide](#-troubleshooting-guide)
13. [Future Roadmap](#-future-roadmap)
14. [License & Acknowledgements](#-license--acknowledgements)

---

## 🌟 Project Overview

**VisionNav_Bot** is an advanced autonomous mobile robot developed using a simulation-first approach in **ROS2 Jazzy** and **Gazebo Harmonic**. It integrates deep learning-based vision (YOLOv8) with traditional control theory (PID), sensor-based obstacle avoidance (2D LiDAR), Simultaneous Localization and Mapping (SLAM), and path-planning/navigation frameworks (Nav2). 

To interact with the robot in real-time, the project features a sleek, futuristic **FastAPI Web HUD Dashboard** that streams live camera feed annotated by YOLOv8, displays active telemetry (speed, angular turn rate, target offsets), and provides a remote Emergency Stop (E-Stop).

### 🔄 The Perception-Decision-Action Loop
```
Gazebo Simulation (World with Target Person, Obstacles, Furniture, Walls)
    │
    ▼ [Sensor Feeds]
Camera Sensor (640x480 RGB @ 30Hz)  &  LiDAR (270° FOV, 10m Range @ 10Hz)
    │
    ▼ [ros_gz_bridge]
ROS2 Topics (/camera/image_raw, /scan, /odom, /tf)
    │
    ├──► detection_node (YOLOv8n Inference + Orange HSV Fallback + Target Lock)
    │     ├──► /target_offset (Offset X, Estimated Distance)
    │     └──► /camera/image_annotated (Bounding box feed)
    │
    ├──► obstacle_avoidance_node (LiDAR 3-Sector Range Analysis)
    │     ├──► /obstacle_detected (Boolean flag)
    │     └──► /avoidance_cmd_vel (Steering override command)
    │
    ▼
decision_node (State machine controller)
    ├──► Receives target offset & distance (applies discrete PID steering: Kp=1.0, Ki=0.1, Kd=0.05)
    ├──► Calculates distance-based speed profile (speeds: far=0.25 m/s, close=0.00 m/s)
    ├──► Processes obstacle override (safety stop + turn away if obstacle detected)
    └──► Publishes /cmd_vel (Twist message command)
    │
    ├──► Gazebo Differential Drive Plugin ──► Robot Movement 🎮
    │
    ├──► slam_toolbox ──► /map (Occupancy Grid generation in real-time)
    │
    ├──► Navigation2 Stack ──► /plan & /local_plan (Global Navfn & Local DWB trajectory path)
    │
    ├──► visualization_node ──► /target_marker (3D Sphere) & /robot_path (Blue trail strip)
    │
    ▼
RViz2 & FastAPI Web HUD Dashboard (Real-time telemetry, live stream, diagnostic HUD)
```

---

## 🚀 Key Features & Development Phases

The project was implemented in 8 progressive phases:

| Phase | Feature | Technology / Library | Status | Description |
|---|---|---|---|---|
| **Phase 0** | Baseline Simulation | Docker, URDF, Gazebo | ✅ Complete | Differential drive base robot with camera, LiDAR, and basic ROS bridges. |
| **Phase 1** | Person-Only Tracking | YOLOv8n, OpenCV, HSV Fallback | ✅ Complete | Dynamic class filtering, min bounding-box area, orange HSV fallback, and 5-frame target retention. |
| **Phase 2** | Distance Estimation | Pinhole Camera Model | ✅ Complete | Computes real-time target distance from box height (Focal Length: 381px, target height: 1.84m). |
| **Phase 3** | PID Steering Controller | Discrete PID Control | ✅ Complete | Implements smooth target centering with anti-windup (clamp ±0.5) and output limits (±1.5 rad/s). |
| **Phase 4** | 3D Visualization | RViz2, Marker Publishers | ✅ Complete | Custom RViz config with 12 displays. Publishes 3D sphere at person position and blue path trail. |
| **Phase 5** | Obstacle Avoidance | 2D LiDAR, Range Filtering | ✅ Complete | Sector division (Left, Front, Right). Intercepts `/cmd_vel` if an obstacle is within 0.8m. |
| **Phase 6** | SLAM Mapping | `slam_toolbox` (Ceres Solver) | ✅ Complete | Graph-based SLAM generates high-fidelity occupancy grid maps (0.05m resolution). |
| **Phase 7** | Autonomous Nav2 | Navigation2 Stack, AMCL | ✅ Complete | Pose-to-pose navigation utilizing DWB local planner, Navfn global planner, and recovery behaviors. |
| **Phase 8** | Web HUD Integration | FastAPI, WebSockets, HTML5 | ✅ Complete | Web UI panel with video streams, responsive telemetry charts, and remote system diagnostics. |

---

## 🎨 System Architecture

### Node Interaction Diagram
```
                          ┌───────────────────────────┐
                          │    Gazebo Sim Environment  │
                          │   (Camera, LiDAR, Odom TF)│
                          └─────────────┬─────────────┘
                                        │
                                        ▼ [ros_gz_bridge]
                          ┌───────────────────────────┐
                          │    ROS2 Messaging Layer   │
                          │ (/camera/image_raw, /scan)│
                          └────┬─────────────────┬────┘
                               │                 │
                               ▼                 ▼
                     ┌──────────────────┐  ┌────────────────────────┐
                     │  detection_node  │  │obstacle_avoidance_node │
                     │  (YOLOv8 + HSV)  │  │(LiDAR Sector Analysis) │
                     └─────────┬────────┘  └─────────────┬──────────┘
                               │ /target_offset          │ /obstacle_detected
                               │                         │ /avoidance_cmd_vel
                               ▼                         ▼
                          ┌─────────────────────────────────┐
                          │          decision_node          │
                          │     (PID Steering & Speed)      │
                          └────────────────┬────────────────┘
                                           │ /cmd_vel
                                           ▼
                     ┌─────────────────────┴─────────────────────┐
                     │                                           │
                     ▼ [Robot Motion]                            ▼ [Visuals & Nav]
          ┌─────────────────────┐                     ┌─────────────────────┐
          │ Gazebo Diff Drive   │                     │  visualization_node │
          │ (Translates to joint│                     │  (Publishes Marker &│
          │ velocities in sim)  │                     │   Path to RViz2)    │
          └─────────────────────┘                     └─────────────────────┘
                     │                                           │
                     ├───────────────► slam_toolbox ─────────────┤ (Creates /map)
                     │                                           │
                     └───────────────► Navigation2 ──────────────┘ (Localizes with AMCL)
                                             │
                                             ▼
                               ┌───────────────────────────┐
                               │     fastapi_bridge        │
                               │ (WebSockets Telemetry HUD)│
                               └───────────────────────────┘
```

---

## 📂 Project Structure

```
VisionNav_Bot/
├── src/
│   ├── visionnav_interfaces/              # Custom ROS2 Message Interface
│   │   ├── msg/
│   │   │   └── TargetOffset.msg           # custom ROS2 msg containing x-offset and distance
│   │   ├── CMakeLists.txt
│   │   └── package.xml
│   │
│   └── visionnav_bot/                     # Main Package
│       ├── visionnav_bot/
│       │   ├── __init__.py
│       │   ├── detection_node.py          # Person tracking using YOLOv8 & HSV fallback
│       │   ├── decision_node.py           # Controller node executing PID gains and speed mapping
│       │   ├── obstacle_avoidance_node.py # LiDAR-based ranges sector-evaluator node
│       │   ├── visualization_node.py      # Publishes marker shapes and path trails in RViz
│       │   ├── fastapi_bridge.py          # FastAPI web server and Websocket bridge 
│       │   └── dashboard.html             # Sleek dark-mode Web HUD control panel
│       ├── launch/
│       │   ├── spawn_robot.launch.py      # Master launch (Simulation + Vision + Decisions + Avoidance)
│       │   ├── rviz.launch.py             # Launches RViz2 with pre-configured dashboard layout
│       │   ├── slam.launch.py             # Launches SLAM node for mapping
│       │   └── nav2.launch.py             # Launches Navigation2 framework parameters
│       ├── config/
│       │   ├── visionnav.rviz             # Custom 12-display RViz configurations
│       │   ├── slam_toolbox.yaml          # SLAM tuning configurations
│       │   └── nav2_params.yaml           # Navigation2 stack planner & controller settings
│       ├── urdf/
│       │   └── visionnav_bot.urdf         # Robot physical model description file
│       ├── worlds/
│       │   └── test_world.sdf             # Gazebo simulation world containing objects and target
│       ├── setup.py
│       └── package.xml
│
├── backups/                               # Phase backups (pre-refactoring storage)
├── yolov8n.pt                             # YOLOv8 weights model (downloaded automatically)
├── ARCHITECTURE.md                        # Detailed architecture, parameters, and design document
├── PROJECT_REPORT.md                      # Extensive multi-chapter college project report
├── AUDIT_REPORT.md                        # Validation audits & test criteria
├── FINAL_SUMMARY.md                       # Comprehensive completion checklist and statistics
├── PPT_OUTLINE.md                         # Presentation slide contents and speaker scripts
└── README.md                              # Main git README document
```

---

## 🛠️ Prerequisites & Setup

### Docker Environment (Recommended)
Using Docker guarantees all dependencies, library versions, and ROS environment paths map properly.

```bash
# Start Docker Container mapping host folder & fastapi port 8000
docker run -it --name visionnav_env \
  -p 8000:8000 \
  -v $(pwd):/workspace \
  osrf/ros:jazzy-desktop
```

### Installation of Dependencies (Inside Container)

Run these commands inside your active workspace to provision required packages:

```bash
# 1. Update APT Repository
apt update

# 2. Install Gazebo Harmonic Sim Integration
apt install -y \
  ros-jazzy-ros-gz \
  ros-jazzy-ros-gz-bridge \
  ros-jazzy-ros-gz-sim \
  ros-jazzy-robot-state-publisher \
  ros-jazzy-rviz2

# 3. Install SLAM & Nav2
apt install -y \
  ros-jazzy-slam-toolbox \
  ros-jazzy-navigation2 \
  ros-jazzy-nav2-bringup

# 4. Install YOLOv8, OpenCV, and Web Server packages
pip install --break-system-packages \
  ultralytics \
  opencv-python \
  fastapi \
  uvicorn \
  websockets
```

---

## 🏗️ Building the Workspace

```bash
# Source ROS environment variables
source /opt/ros/jazzy/setup.bash

# Navigate to workspace and build packages
cd /workspace
colcon build --symlink-install --packages-select visionnav_interfaces visionnav_bot

# Source workspace install tree
source install/setup.bash
```

To verify the build compiled and registered with your workspace:
```bash
ros2 pkg list | grep visionnav
# Expected: 
# visionnav_bot
# visionnav_interfaces
```

---

## 🚦 Running the Simulation

You can launch components individually or run the entire system using the master launch configuration.

### Option 1: Launch Master Integrated System (Recommended)
This launches the Gazebo simulation world, bridges all parameters, initiates YOLOv8 camera detection, the PID decision controller, LiDAR obstacle avoidance, and opens RViz2.

```bash
ros2 launch visionnav_bot spawn_robot.launch.py rviz:=true
```

### Option 2: Run Separate Components

```bash
# Run Simulation & bridges only
ros2 launch visionnav_bot spawn_robot.launch.py rviz:=false

# Start the Web HUD Control Dashboard (fastapi_bridge)
ros2 run visionnav_bot fastapi_bridge

# Start Mapping System (SLAM)
ros2 launch visionnav_bot slam.launch.py

# Start Nav2 Path Planner & Costmaps
ros2 launch visionnav_bot nav2.launch.py

# Launch RViz configuration panel
ros2 launch visionnav_bot rviz.launch.py
```

---

## 💻 FastAPI Web HUD Dashboard

Once the `fastapi_bridge` node runs, open your browser and navigate to:
👉 **[http://localhost:8000](http://localhost:8000)**

### HUD Panel Features:
*   **Live Optical Stream**: Features low-latency JPEG compression overlay showing real-time target locks.
*   **Reactive telemetry displays**: Renders linear velocities, angular steering rates, and tracking offset metrics.
*   **Blinking target Lock HUD**: Overlays interactive corner-brackets around the tracked person box.
*   **Active status checks**: Displays ROS2 bridge health status and active node diagnostics.
*   **Tactical radar sweep**: Visualizes target positions relative to the robot.
*   **Emergency stop (E-Stop)**: Click the **EMERGENCY HALT** button to send instant zero-velocities override packets.

---

## 📊 Topic & Node Reference

### Topic Interface Definitions

| Topic | Message Type | Direction | Publisher / Subscriber | Purpose |
|---|---|---|---|---|
| `/camera/image_raw` | `sensor_msgs/Image` | Sub | `detection_node` | Raw image stream from Gazebo camera sensor. |
| `/camera/image_annotated`| `sensor_msgs/Image` | Pub | `detection_node` | Image frame with YOLO bounding boxes overlay. |
| `/target_offset` | `visionnav_interfaces/TargetOffset`| Pub / Sub | `detection_node` ──► `decision_node` | Publishes X offset and computed target distance. |
| `/scan` | `sensor_msgs/LaserScan` | Sub | `obstacle_avoidance_node` | LiDAR scan data for obstacle mapping. |
| `/obstacle_detected` | `std_msgs/Bool` | Pub / Sub | `obstacle_avoidance_node` ──► `decision_node` | Set to `True` if obstacle is < 0.8m. |
| `/avoidance_cmd_vel` | `geometry_msgs/Twist` | Pub / Sub | `obstacle_avoidance_node` ──► `decision_node`| Target velocity command during avoidance maneuver. |
| `/cmd_vel` | `geometry_msgs/Twist` | Pub / Sub | `decision_node` ──► Gazebo Plugin | Linear and Angular velocity commands. |
| `/target_marker` | `visualization_msgs/Marker` | Pub | `visualization_node` | Publishes 3D sphere marker at target location. |
| `/robot_path` | `visualization_msgs/Marker` | Pub | `visualization_node` | Publishes continuous line strip trail. |
| `/map` | `nav_msgs/OccupancyGrid` | Pub | `slam_toolbox` | Occupancy grid map. |

### Core ROS2 Nodes

*   **`detection_node`**: Uses YOLOv8n to locate people in the camera frame. If YOLO fails, it falls back to orange HSV color segmentation. It computes target offsets and estimates distances, publishing a `TargetOffset` message.
*   **`decision_node`**: Translates target offset to angular steering velocity using a PID loop. It adjusts linear speed dynamically based on the target's distance and halts/redirects the robot if `/obstacle_detected` is published.
*   **`obstacle_avoidance_node`**: Monitors LiDAR scan ranges. If a scan reading in the front 60-degree sector drops below 0.8m, it sets the obstacle detected flag and outputs steering commands to turn away.
*   **`visualization_node`**: Listens to odometry and target offsets to output marker shapes (3D tracking sphere and path line-strip trail) for visualization in RViz.
*   **`fastapi_bridge`**: Hosts a FastAPI web server, converting ROS image inputs to a WebSocket JPEG stream and routing telemetry messages.

---

## ⚙️ Parameter Configurations

You can modify these parameters inside the node source files to tune performance:

### PID Steer Controller Configurations
*   `Kp = 1.0`: Proportional gain. Adjusts steering aggressiveness.
*   `Ki = 0.1`: Integral gain. Accumulates errors over time to eliminate steady-state offsets.
*   `Kd = 0.05`: Derivative gain. Dampens overshoot and oscillations.
*   `integral_max = 0.5`: Anti-windup limit. Clamps the accumulated integral error.
*   `max_angular = 1.5 rad/s`: Maximum rotation rate allowed for steering.

### Speed Profiles (Distance-Based)
*   Target distance `> 2.5m` ──► Moves at maximum speed: `0.25 m/s`
*   Target distance `1.0m to 2.5m` ──► Linearly interpolates speed: `0.08 m/s` to `0.15 m/s`
*   Target distance `< 1.0m` ──► Safely stops in front of target: `0.00 m/s`

### Obstacle Avoidance Constraints
*   `safety_distance = 0.8m`: Obstacle activation threshold.
*   `avoidance_turn_speed = 0.5 rad/s`: Turn rate used when avoiding obstacles.
*   `scan_angle_window = 30.0°`: Front sector window width (±30° from center).

---

## 📝 Testing & Validation Checklist

Perform these tests to verify each component of the robot:

- [x] **Phase 0 Baseline check**: Verify raw image publisher rate.
  ```bash
  ros2 topic hz /camera/image_raw
  # Expected output: ~7.0 to 9.0 Hz
  ```
- [x] **Phase 1 YOLO/HSV validation**: Print active offsets while placing a target in front of camera.
  ```bash
  ros2 topic echo /target_offset
  # Expected: offset_x updates in [-1.0, 1.0] and distance updates.
  ```
- [x] **Phase 3 PID verification**: Command the robot to steer towards a target. Verify that angular rates update smoothly on `/cmd_vel` without sudden jerks.
- [x] **Phase 5 Obstacle override check**: Run the robot in the simulation and stand in front of it. Verify `/obstacle_detected` is set to `True` and the robot halts and turns away.
  ```bash
  ros2 topic echo /obstacle_detected
  ```
- [x] **Phase 6 SLAM Mapping test**: Drive the robot around the environment. Verify `/map` publishes and visualizes in RViz.
- [x] **Phase 8 Web HUD inspection**: Navigate to `http://localhost:8000`. Verify that the annotated video stream loads and the Emergency Halt halts the robot.

---

## 🔍 Troubleshooting Guide

| Issue | Potential Cause | Troubleshooting Steps |
|---|---|---|
| **YOLO model download fails** | Docker container lacks internet connection. | Ensure host internet is shared. Alternatively, copy `yolov8n.pt` into the workspace root on your host before starting. |
| **No `/target_offset` published** | YOLO fails to detect synthetic primitives. | The node automatically switches to HSV fallback. Ensure the target object in your Gazebo environment is colored bright orange. |
| **Robot does not move** | Spawn height parameter is too low, causing collision meshes to stick to the floor. | Adjust the Z spawn height to `-z 0.15` in `spawn_robot.launch.py`. |
| **Slow annotated stream FPS** | High YOLO CPU inference latency. | Use a GPU-enabled container if available, or decrease image resolution in URDF. |
| **SLAM /map does not update** | `slam_toolbox` package is missing. | Run `apt install ros-jazzy-slam-toolbox` inside the container. |
| **FastAPI HUD offline** | Port 8000 is occupied or not mapped in Docker. | Ensure port mapping `-p 8000:8000` is active when running `docker run`. |

---

## 🔮 Future Roadmap

1.  **Hardware Prototyping**: Deploy onto a physical differential-drive robot using a Raspberry Pi 4, RPLiDAR A1, and a Pi Camera Module.
2.  **Visual SLAM**: Integrate depth-camera libraries (e.g., RTAB-Map) to replace 2D mapping with 3D point cloud generation.
3.  **Dynamic Target Identification**: Implement DeepSORT tracking to follow specific individuals in multi-person environments.
4.  **Social Navigation**: Train deep reinforcement learning models using Nav2 social costmap layers to maintain polite distances from humans.
5.  **Multi-Robot Collaboration**: Share occupancy maps across a robot swarm to explore unknown environments faster.

---

## 📜 License & Acknowledgements

This project is licensed under the MIT License - see the `LICENSE` file for details.

Special thanks to:
*   **Open Source Robotics Foundation (OSRF)** for ROS2 Jazzy and Gazebo Harmonic.
*   **Ultralytics** for the YOLOv8 object detection framework.
*   **Steve Macenski** and the Nav2 / SLAM Toolbox maintainers.
*   **FastAPI / Uvicorn** developers for high-speed Python web server frameworks.
