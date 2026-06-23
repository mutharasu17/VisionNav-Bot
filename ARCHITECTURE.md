# VisionNav_Bot — Architecture Documentation

> Complete technical architecture for the AI-powered autonomous mobile robot

---

## 1. System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         GAZEBO HARMONIC SIMULATION                          │
│                                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────────┐  │
│  │   World     │  │   Robot     │  │   Camera    │  │  LiDAR (270°)   │  │
│  │ test_world  │  │ (URDF)      │  │ 640×480@30Hz│  │ 360@10Hz, 10m   │  │
│  │ 6 objects   │  │ Diff Drive  │  │ OGRE2       │  │ gpu_lidar       │  │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────────┘  │
│                                                                             │
│  Plugins: gz-sim-diff-drive-system, gz-sim-scene-broadcaster, sensors       │
│  Physics: ODE, max_step=0.001s, real_time_factor=1.0                        │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
                              ┌───────┴───────┐
                              │ ros_gz_bridge │
                              │ (parameter)   │
                              └───────┬───────┘
                                      │
┌─────────────────────────────────────┴───────────────────────────────────────┐
│                         ROS2 JAZZY TOPIC LAYER                              │
│                                                                             │
│  /camera/image_raw    sensor_msgs/Image        ← Gazebo → ROS              │
│  /scan                sensor_msgs/LaserScan    ← Gazebo → ROS              │
│  /odom                nav_msgs/Odometry      ← Gazebo → ROS              │
│  /tf                  tf2_msgs/TFMessage     ← Gazebo → ROS              │
│  /tf_static           tf2_msgs/TFMessage     ← Gazebo → ROS              │
│  /cmd_vel             geometry_msgs/Twist    ← ROS → Gazebo              │
│  /clock               rosgraph_msgs/Clock    ← Gazebo → ROS              │
│                                                                             │
│  ──────────────────── CUSTOM TOPICS ────────────────────                    │
│  /target_offset       visionnav_interfaces/TargetOffset                     │
│  /camera/image_annotated  sensor_msgs/Image                                 │
│  /obstacle_detected   std_msgs/Bool                                         │
│  /avoidance_cmd_vel   geometry_msgs/Twist                                   │
│  /target_marker       visualization_msgs/Marker                             │
│  /robot_path          visualization_msgs/Marker                             │
│  /map                 nav_msgs/OccupancyGrid                                │
│  /plan                nav_msgs/Path                                          │
│  /local_plan          nav_msgs/Path                                          │
│  /amcl_pose           geometry_msgs/PoseWithCovarianceStamped                 │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
┌─────────────────────────────────────┴───────────────────────────────────────┐
│                         PERCEPTION & DECISION LAYER                          │
│                                                                             │
│  ┌─────────────────────┐    ┌─────────────────────┐                       │
│  │   detection_node     │    │ obstacle_avoidance   │                       │
│  │   (YOLOv8n + HSV)  │    │   (LiDAR sectors)    │                       │
│  │                     │    │                     │                       │
│  │  Sub: /camera/      │    │  Sub: /scan          │                       │
│  │  Pub: /target_     │    │  Pub: /obstacle_    │                       │
│  │       offset       │    │       detected      │                       │
│  │       /camera/     │    │       /avoidance_   │                       │
│  │       image_       │    │       cmd_vel       │                       │
│  │       annotated    │    │                     │                       │
│  └──────────┬──────────┘    └──────────┬──────────┘                       │
│             │                            │                                  │
│             │ /target_offset            │ /obstacle_detected               │
│             │ (offset_x, distance)      │ /avoidance_cmd_vel              │
│             │                            │                                  │
│             └────────────────────────────┼──────────────────────────────────┘
│                                          │                                  │
│                              ┌───────────┴───────────┐                    │
│                              │     decision_node      │                    │
│                              │  (PID + Distance +    │                    │
│                              │   Obstacle Override)   │                    │
│                              │                         │                    │
│                              │  Sub: /target_offset   │                    │
│                              │       /obstacle_       │                    │
│                              │       detected         │                    │
│                              │       /avoidance_      │                    │
│                              │       cmd_vel          │                    │
│                              │  Pub: /cmd_vel         │                    │
│                              │                         │                    │
│                              │  PID: Kp=1.0, Ki=0.1,  │                    │
│                              │       Kd=0.05          │                    │
│                              │  Anti-windup: ±0.5     │                    │
│                              │  Output: ±1.5 rad/s    │                    │
│                              │  Distance:             │                    │
│                              │    far→0.25m/s         │                    │
│                              │    close→0.00m/s      │                    │
│                              │  Search: 0.3 rad/s     │                    │
│                              └───────────┬───────────┘                    │
│                                          │ /cmd_vel                        │
│                                          │                                  │
│                              ┌───────────┴───────────┐                    │
│                              │  Gazebo Diff Drive     │                    │
│                              │  (cmd_vel → wheels)    │                    │
│                              └───────────────────────┘                    │
│                                                                             │
│  ──────────────────── VISUALIZATION ────────────────────                    │
│  ┌─────────────────────┐    ┌─────────────────────┐                       │
│  │ visualization_node   │    │       RViz2         │                       │
│  │                     │    │                     │                       │
│  │  Sub: /target_      │    │  Displays: 12       │                       │
│  │       offset, /odom │    │  RobotModel, TF,    │                       │
│  │  Pub: /target_      │    │  Camera, Map,       │                       │
│  │       marker        │    │  LaserScan, Path    │                       │
│  │       /robot_path   │    │                     │                       │
│  └─────────────────────┘    └─────────────────────┘                       │
│                                                                             │
│  ──────────────────── MAPPING & NAVIGATION ────────────────────            │
│  ┌─────────────────────┐    ┌─────────────────────┐                         │
│  │   slam_toolbox      │    │    Navigation2      │                         │
│  │                     │    │                     │                         │
│  │  Sub: /scan        │    │  AMCL (localization)│                         │
│  │  Pub: /map         │    │  Planner (Navfn)    │                         │
│  │       /map_        │    │  Controller (DWB)   │                         │
│  │       metadata     │    │  BT Navigator       │                         │
│  │                     │    │  Recoveries         │                         │
│  │  Solver: Ceres     │    │                     │                         │
│  │  Resolution: 0.05m │    │  Input: /scan, /map │                         │
│  │  Loop closing: Yes  │    │       /odom, /tf   │                         │
│  │                     │    │  Output: /plan      │                         │
│  │                     │    │         /local_plan │                         │
│  │                     │    │         /cmd_vel_   │                         │
│  │                     │    │         nav2        │                         │
│  └─────────────────────┘    └─────────────────────┘                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Node Communication Graph

```
                    ┌─────────────────┐
                    │  Gazebo World   │
                    │  (simulation)   │
                    └────────┬────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
              ▼              ▼              ▼
        ┌─────────┐   ┌─────────┐   ┌─────────┐
        │ Camera  │   │ LiDAR   │   │ Odom/TF │
        │ Sensor  │   │ Sensor  │   │ Plugin  │
        └────┬────┘   └────┬────┘   └────┬────┘
             │             │             │
             │    ┌────────┴────────┐    │
             │    │  ros_gz_bridge    │    │
             │    └────────┬────────┘    │
             │             │             │
             ▼             ▼             ▼
    ┌──────────────┐ ┌──────────┐ ┌──────────────┐
    │/camera/image_│ │  /scan   │ │/odom, /tf,   │
    │    raw       │ │          │ │ /tf_static   │
    └──────┬───────┘ └─────┬────┘ └──────┬───────┘
           │               │             │
           ▼               │             │
    ┌──────────────┐       │             │
    │ detection_   │       │             │
    │   node       │       │             │
    │ (YOLOv8)     │       │             │
    └──────┬───────┘       │             │
           │               │             │
    ┌──────┴───────┐       │             │
    │ /target_     │◄──────┘             │
    │   offset     │                     │
    │ (offset_x,   │                     │
    │  distance)   │                     │
    └──────┬───────┘                     │
           │                             │
           ▼                             │
    ┌──────────────┐                    │
    │  obstacle_   │◄───────────────────┘
    │ avoidance_   │  (also uses /scan)
    │   node       │
    └──────┬───────┘
           │
    ┌──────┴───────┐
    │/obstacle_    │──────┐
    │  detected    │      │
    │/avoidance_   │      │
    │  cmd_vel     │      │
    └──────────────┘      │
                          │
                          ▼
                   ┌──────────────┐
                   │  decision_   │◄────────────────────┐
                   │   node       │                       │
                   │ (PID + Dist) │                       │
                   │              │                       │
                   │ Sub: /target_│                       │
                   │  offset      │                       │
                   │      /obstacle_                      │
                   │  detected    │                       │
                   │      /avoidance_                     │
                   │  cmd_vel     │                       │
                   │ Pub: /cmd_vel│                       │
                   └──────┬───────┘                       │
                          │                               │
                          ▼                               │
                   ┌──────────────┐                       │
                   │ Gazebo Diff  │                       │
                   │   Drive      │                       │
                   └──────────────┘                       │
                                                          │
                   ┌──────────────────────────────────────┘
                   │
                   ▼
            ┌──────────────┐
            │/odom ────────┼───────────────────────┐
            │              │                       │
            │              ▼                       │
            │       ┌──────────────┐              │
            │       │visualization_│              │
            │       │   node       │              │
            │       │              │              │
            │       │Pub: /target_ │              │
            │       │  marker      │              │
            │       │     /robot_  │              │
            │       │  path        │              │
            │       └──────────────┘              │
            │                                      │
            │              ┌──────────────┐       │
            │              │  slam_       │       │
            │              │  toolbox     │◄──────┘
            │              │              │  (also /scan)
            │              │Pub: /map     │
            │              │     /map_    │
            │              │  metadata    │
            │              └──────────────┘
            │
            │              ┌──────────────┐
            │              │  Navigation2 │
            │              │              │
            │              │Input: /scan, │
            │              │ /map, /odom, │
            │              │ /tf          │
            │              │Output: /plan,│
            │              │ /local_plan, │
            │              │ /cmd_vel_nav2│
            │              └──────────────┘
            │
            ▼
     ┌──────────────┐
     │    RViz2     │
     │  12 displays │
     └──────────────┘
```

---

## 3. Phase-wise Feature Matrix

| Phase | Feature | Node | Topic In | Topic Out | Technology |
|-------|---------|------|----------|-----------|------------|
| 0 | Baseline | — | — | — | Docker, ROS2, Gazebo |
| 1 | Person Detection | detection_node | /camera/image_raw | /target_offset, /camera/image_annotated | YOLOv8n, OpenCV |
| 2 | Distance Estimation | detection_node | /camera/image_raw | /target_offset (with distance) | Pinhole model |
| 3 | PID Control | decision_node | /target_offset | /cmd_vel | PID (Kp, Ki, Kd) |
| 4 | RViz Viz | visualization_node | /target_offset, /odom | /target_marker, /robot_path | RViz2, Markers |
| 5 | Obstacle Avoidance | obstacle_avoidance_node | /scan | /obstacle_detected, /avoidance_cmd_vel | LiDAR, Sectors |
| 6 | SLAM Mapping | slam_toolbox | /scan | /map, /map_metadata | Ceres, Graph SLAM |
| 7 | Navigation2 | Nav2 stack | /scan, /map, /odom, /tf | /plan, /local_plan, /cmd_vel_nav2 | AMCL, DWB, Navfn |
| 8 | Integration | spawn_robot.launch.py | — | — | Launch system |

---

## 4. Data Flow by Message Type

### sensor_msgs/Image
```
Gazebo Camera → /camera/image_raw → ros_gz_bridge → detection_node → /camera/image_annotated → RViz
```

### sensor_msgs/LaserScan
```
Gazebo LiDAR → /scan → ros_gz_bridge → obstacle_avoidance_node → /obstacle_detected
                                                    ↓
                                              slam_toolbox → /map
                                                    ↓
                                              Navigation2 → /plan, /local_plan
                                                    ↓
                                              RViz (LaserScan display)
```

### visionnav_interfaces/TargetOffset
```
detection_node → /target_offset → decision_node → /cmd_vel
                                      ↓
                                visualization_node → /target_marker
```

### geometry_msgs/Twist
```
obstacle_avoidance_node ──→ /avoidance_cmd_vel ──┐
                                                  ├──→ decision_node → /cmd_vel → Gazebo
decision_node (PID) ─────→ internal computation ──┘

Navigation2 controller ──→ /cmd_vel_nav2 (separate, not bridged)
```

### nav_msgs/OccupancyGrid
```
slam_toolbox → /map → Navigation2 (AMCL, planner)
                  → RViz (Map display)
```

### visualization_msgs/Marker
```
visualization_node → /target_marker → RViz (Marker display)
                   → /robot_path → RViz (Path display)
```

---

## 5. Configuration Parameters

### PID Controller (decision_node)

| Parameter | Value | Description |
|-----------|-------|-------------|
| Kp | 1.0 | Proportional gain |
| Ki | 0.1 | Integral gain |
| Kd | 0.05 | Derivative gain |
| integral_max | 0.5 | Anti-windup clamp |
| max_angular | 1.5 | Output saturation (rad/s) |
| centre_thresh | 0.15 | Centred region threshold |
| timeout | 2.0 | Search mode trigger (s) |
| scan_angular | 0.3 | Search spin speed (rad/s) |

### Distance-based Speed (decision_node)

| Parameter | Value | Description |
|-----------|-------|-------------|
| far_threshold | 2.5 m | Fast speed threshold |
| close_threshold | 1.0 m | Stop threshold |
| speed_far | 0.25 m/s | Fast forward speed |
| speed_medium | 0.15 m/s | Medium forward speed |
| speed_close | 0.00 m/s | Stop |
| creep_speed | 0.08 m/s | Off-centre forward speed |

### Obstacle Avoidance (obstacle_avoidance_node)

| Parameter | Value | Description |
|-----------|-------|-------------|
| safety_distance | 0.8 m | Obstacle detection threshold |
| avoidance_turn_speed | 0.5 rad/s | Turn away speed |
| scan_angle_window | 30° | Front sector half-width |

### LiDAR (URDF)

| Parameter | Value | Description |
|-----------|-------|-------------|
| type | gpu_lidar | Gazebo sensor type |
| samples | 360 | Angular resolution |
| min_angle | -2.356 rad (-135°) | Start angle |
| max_angle | 2.356 rad (+135°) | End angle |
| min_range | 0.08 m | Minimum detectable distance |
| max_range | 10.0 m | Maximum detectable distance |
| update_rate | 10 Hz | Publication frequency |
| noise_stddev | 0.01 m | Gaussian noise |

### Camera (URDF)

| Parameter | Value | Description |
|-----------|-------|-------------|
| width | 640 | Image width (px) |
| height | 480 | Image height (px) |
| hfov | 1.396 rad (80°) | Horizontal field of view |
| update_rate | 30 Hz | Frame rate |
| focal_length | 381 px | Computed from hfov |

### SLAM (slam_toolbox.yaml)

| Parameter | Value | Description |
|-----------|-------|-------------|
| solver | Ceres | Optimization backend |
| resolution | 0.05 m | Map cell size |
| max_laser_range | 10.0 m | Maximum scan range |
| minimum_travel_distance | 0.5 m | Scan insertion threshold |
| loop_search_maximum_distance | 3.0 m | Loop closure radius |
| do_loop_closing | true | Enable loop closure |

### Navigation2 (nav2_params.yaml)

| Parameter | Value | Description |
|-----------|-------|-------------|
| planner | Navfn | Global planner (Dijkstra) |
| controller | DWB | Local controller (Dynamic Window) |
| max_particles | 2000 | AMCL particle count |
| xy_goal_tolerance | 0.25 m | Position tolerance |
| yaw_goal_tolerance | 0.25 rad | Orientation tolerance |
| robot_radius | 0.22 m | From URDF |
| inflation_radius | 0.55 m | Safety buffer |

---

## 6. Design Decisions

### Why YOLOv8n (Nano)?
- Fastest inference on CPU (~50 ms)
- Smallest model size (3.2 MB)
- COCO pre-trained on 80 classes
- Easy to fine-tune with custom data

### Why Colour Fallback?
- YOLO is trained on real-world photos, not synthetic Gazebo primitives
- Smooth boxes/cylinders may not trigger YOLO with high confidence
- HSV orange detection provides reliable backup for person tracking
- Extensible to other colours (blue for bottle, green for chair)

### Why PID instead of MPC?
- PID is simpler to tune and debug
- Sufficient for differential drive steering
- Low computational overhead
- Well-understood stability properties

### Why slam_toolbox instead of Cartographer?
- Better ROS2 integration
- Online synchronous mode available
- Ceres solver for robust optimization
- Active maintenance by Steve Macenski

### Why Navigation2 instead of custom planner?
- Industry standard for ROS2 navigation
- Modular plugin architecture
- Behavior trees for complex missions
- Recovery behaviors for robustness

---

## 7. Testing Strategy

### Unit Tests
- detection_node: Test with synthetic images (orange box → person)
- decision_node: Test PID with step input (offset = 0.5 → 0)
- obstacle_avoidance_node: Test with fake LaserScan (front obstacle)

### Integration Tests
- Full launch: verify all nodes start
- Topic connectivity: verify all expected topics publish
- End-to-end: robot follows person in Gazebo

### Performance Tests
- Detection latency: measure YOLO inference time
- Control frequency: verify 10 Hz PID loop
- SLAM accuracy: compare generated map to ground truth
- Navigation success: measure goal reaching rate

---

## 8. Deployment Roadmap

### Simulation (Current)
- ✅ All 8 phases implemented
- ✅ Validated in Gazebo Harmonic
- ✅ Docker containerized

### Hardware Prototype (Next)
- Raspberry Pi 4 + Ubuntu 24.04
- RPLiDAR A1 (2D LiDAR)
- PiCamera Module v2
- Motor driver + chassis
- Battery pack

### Production (Future)
- Custom PCB for sensor integration
- IP67 enclosure for outdoor use
- 4G/WiFi connectivity
- Cloud dashboard
- Fleet management

---

*End of Architecture Documentation*
