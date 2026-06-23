# VisionNav Bot

A ROS2 Jazzy + Gazebo Harmonic project demonstrating visual servoing. This project utilizes a 2-wheeled differential drive robot that uses a simulated camera and YOLOv8 to track and follow objects dynamically.

## Project Structure
The workspace contains two core packages:
- `visionnav_interfaces`: A custom message package containing the `TargetOffset.msg` used for robust, timestamped offset tracking.
- `visionnav_bot`: The main Python package containing the perception and control logic, alongside the URDF and launch files.

### 📂 File Tree
```text
VisionNav_Bot/
├── README.md
└── src/
    ├── visionnav_interfaces/
    │   ├── package.xml
    │   ├── CMakeLists.txt
    │   └── msg/
    │       └── TargetOffset.msg
    └── visionnav_bot/
        ├── package.xml
        ├── setup.py
        ├── setup.cfg
        ├── launch/
        │   └── spawn_robot.launch.py
        ├── urdf/
        │   └── visionnav_bot.urdf
        └── visionnav_bot/
            ├── __init__.py
            ├── detection_node.py
            └── decision_node.py
```

## Completed Features
1. **Simulation & Physics**: A custom `.urdf` integrating `gz-sim-diff-drive-system` and `gz-sim-sensors-system`.
2. **ROS2/Gazebo Bridge**: Fully configured `ros_gz_bridge` translating Gazebo Harmonic physics into native ROS2 Jazzy topics.
3. **Perception Engine**: A `detection_node` bridging `sensor_msgs/Image` to OpenCV natively, running YOLOv8n object detection, and publishing a timestamped `TargetOffset`.
4. **Navigation Control**: A `decision_node` executing a Proportional Controller (P-Controller) that safely checks timestamps and issues `geometry_msgs/Twist` vectors to track and follow objects.

## Execution Guide (Ubuntu 24.04 / Docker)

### Prerequisites
Make sure your container has the following installed:
```bash
sudo apt update
sudo apt install python3-opencv ros-jazzy-cv-bridge ros-jazzy-ros-gz
pip install ultralytics
```

### 1. Compile the Workspace
Navigate to the root of the workspace and build:
```bash
cd /workspace
colcon build --symlink-install
source install/setup.bash
```

### 2. Spawn the Robot
```bash
ros2 launch visionnav_bot spawn_robot.launch.py
```

### 3. Start AI Tracking
In a new terminal (don't forget to `source install/setup.bash`):
```bash
ros2 run visionnav_bot detection_node
```
*Drop an object in front of the robot inside Gazebo Harmonic.*

### 4. Engage Navigation Control
In a third terminal (source the setup file again):
```bash
ros2 run visionnav_bot decision_node
```
*Drag the object horizontally across the Gazebo Harmonic camera view to watch the wheels react and center the robot.*
