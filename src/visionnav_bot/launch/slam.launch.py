# pyrefly: ignore [missing-import]
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    pkg_visionnav = get_package_share_directory('visionnav_bot')
    slam_config = os.path.join(pkg_visionnav, 'config', 'slam_toolbox.yaml')

    # slam_toolbox node for online synchronous mapping
    slam_node = Node(
        package='slam_toolbox',
        executable='sync_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[
            slam_config,
            {'use_sim_time': True},
            {'mode': 'mapping'},  # online mapping mode
        ],
        remappings=[
            ('/scan', '/scan'),
        ],
    )

    return LaunchDescription([slam_node])
