# pyrefly: ignore [missing-import]
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch.conditions import IfCondition
from launch_ros.actions import Node


def generate_launch_description():
    # Force the environment variable to prevent the NoneType launch crash in ros_gz_sim
    os.environ['GZ_VERSION'] = 'harmonic'

    pkg_visionnav = get_package_share_directory('visionnav_bot')
    urdf_file = os.path.join(pkg_visionnav, 'urdf', 'visionnav_bot.urdf')
    world_file = os.path.join(pkg_visionnav, 'worlds', 'test_world.sdf')
    rviz_config = os.path.join(pkg_visionnav, 'config', 'visionnav.rviz')

    with open(urdf_file, 'r') as infp:
        robot_desc = infp.read()

    # Launch arguments
    rviz_arg = DeclareLaunchArgument(
        'rviz',
        default_value='false',
        description='Launch RViz2 for visualization'
    )
    rviz = LaunchConfiguration('rviz')

    # Robot State Publisher
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[
            {'robot_description': robot_desc},
            {'use_sim_time': True},
        ]
    )

    # Launch Gazebo Harmonic (server-only, headless)
    pkg_ros_gz_sim = get_package_share_directory('ros_gz_sim')
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ros_gz_sim, 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments=[('gz_args', f'-r -s --headless-rendering {world_file}')]
    )

    # Spawn Entity in Gazebo Harmonic
    spawn_entity = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=['-name', 'visionnav_bot', '-string', robot_desc, '-z', '0.15'],
        output='screen'
    )

    # Bridge ROS2 ↔ Gazebo Harmonic
    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/camera/image_raw@sensor_msgs/msg/Image[gz.msgs.Image',
            '/camera/camera_info@sensor_msgs/msg/CameraInfo[gz.msgs.CameraInfo',
            '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
            # PHASE 4: Odometry and TF bridges for RViz
            '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
            '/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V',
            '/tf_static@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V',
            # PHASE 5: LiDAR scan bridge
            '/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
        ],
        parameters=[{'use_sim_time': True}],
        output='screen'
    )

    # Detection Node (YOLO inference + colour fallback)
    detection_node = Node(
        package='visionnav_bot',
        executable='detection_node',
        name='detection_node',
        output='screen',
        parameters=[{'use_sim_time': True}]
    )

    # Decision Node (PID velocity control + distance-aware + search mode)
    decision_node = Node(
        package='visionnav_bot',
        executable='decision_node',
        name='decision_node',
        output='screen',
        parameters=[{'use_sim_time': True}]
    )

    # PHASE 4: Visualization Node (RViz markers + path trail)
    visualization_node = Node(
        package='visionnav_bot',
        executable='visualization_node',
        name='visualization_node',
        output='screen',
        parameters=[{'use_sim_time': True}]
    )

    # PHASE 4: RViz (optional, launched with rviz:=true)
    rviz_node = Node(
        condition=IfCondition(rviz),
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config],
        parameters=[{'use_sim_time': True}],
        output='screen'
    )

    # PHASE 5: Obstacle Avoidance Node (LiDAR-based safety)
    obstacle_avoidance_node = Node(
        package='visionnav_bot',
        executable='obstacle_avoidance_node',
        name='obstacle_avoidance_node',
        output='screen',
        parameters=[{'use_sim_time': True}]
    )

    # Optional: FastAPI Dashboard Bridge
    # fastapi_bridge = Node(
    #     package='visionnav_bot',
    #     executable='fastapi_bridge',
    #     name='fastapi_bridge',
    #     output='screen',
    #     parameters=[{'use_sim_time': True}]
    # )

    # PHASE 6: SLAM Toolbox (online synchronous mapping)
    slam_node = Node(
        package='slam_toolbox',
        executable='sync_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[
            os.path.join(pkg_visionnav, 'config', 'slam_toolbox.yaml'),
            {'use_sim_time': True},
            {'mode': 'mapping'},
        ],
        remappings=[('/scan', '/scan')],
    )

    # PHASE 7: Navigation2 (AMCL + Planner + Controller + BT Navigator)
    nav2_node = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_visionnav, 'launch', 'nav2.launch.py')
        )
    )

    return LaunchDescription([
        rviz_arg,
        robot_state_publisher_node,
        gazebo,
        spawn_entity,
        bridge,
        detection_node,
        decision_node,
        visualization_node,
        obstacle_avoidance_node,
        slam_node,
        nav2_node,
        rviz_node,
        # fastapi_bridge,
    ])
