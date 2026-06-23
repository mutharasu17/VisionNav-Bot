# pyrefly: ignore [missing-import]
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    pkg_visionnav = get_package_share_directory('visionnav_bot')
    rviz_config = os.path.join(pkg_visionnav, 'config', 'visionnav.rviz')

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config],
        parameters=[{'use_sim_time': True}],
        output='screen'
    )

    return LaunchDescription([rviz_node])
