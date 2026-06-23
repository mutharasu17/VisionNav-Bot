# pyrefly: ignore [missing-import]
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from nav2_common.launch import RewrittenYaml


def generate_launch_description():
    pkg_visionnav = get_package_share_directory('visionnav_bot')
    nav2_params = os.path.join(pkg_visionnav, 'config', 'nav2_params.yaml')

    # RewrittenYaml loads the params file with substitutions
    param_substitutions = {
        'use_sim_time': 'True',
        'autostart': 'True',
    }

    configured_params = RewrittenYaml(
        source_file=nav2_params,
        root_key='',
        param_rewrites=param_substitutions,
        convert_types=True
    )

    # Lifecycle manager for Nav2 nodes
    lifecycle_manager = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_navigation',
        output='screen',
        parameters=[{
            'use_sim_time': True,
            'autostart': True,
            'node_names': [
                'amcl',
                'planner_server',
                'controller_server',
                'bt_navigator',
                'recoveries_server',
                'waypoint_follower',
                'velocity_smoother',
            ],
            'bond_timeout': 0.0,
        }]
    )

    # AMCL — localization using existing /scan and /map
    amcl = Node(
        package='nav2_amcl',
        executable='amcl',
        name='amcl',
        output='screen',
        parameters=[configured_params],
        remappings=[('/scan', '/scan'), ('/map', '/map')],
    )

    # Planner server — global path planning
    planner_server = Node(
        package='nav2_planner',
        executable='planner_server',
        name='planner_server',
        output='screen',
        parameters=[configured_params],
        remappings=[('/costmap', '/global_costmap')],
    )

    # Controller server — local trajectory following (DWB)
    controller_server = Node(
        package='nav2_controller',
        executable='controller_server',
        name='controller_server',
        output='screen',
        parameters=[configured_params],
        remappings=[('/cmd_vel', '/cmd_vel_nav2')],
    )

    # BT Navigator — behavior tree execution
    bt_navigator = Node(
        package='nav2_bt_navigator',
        executable='bt_navigator',
        name='bt_navigator',
        output='screen',
        parameters=[configured_params],
    )

    # Recoveries server — spin, backup, wait
    recoveries_server = Node(
        package='nav2_recoveries',
        executable='recoveries_server',
        name='recoveries_server',
        output='screen',
        parameters=[configured_params],
    )

    # Waypoint follower
    waypoint_follower = Node(
        package='nav2_waypoint_follower',
        executable='waypoint_follower',
        name='waypoint_follower',
        output='screen',
        parameters=[configured_params],
    )

    # Velocity smoother
    velocity_smoother = Node(
        package='nav2_velocity_smoother',
        executable='velocity_smoother',
        name='velocity_smoother',
        output='screen',
        parameters=[configured_params],
    )

    return LaunchDescription([
        lifecycle_manager,
        amcl,
        planner_server,
        controller_server,
        bt_navigator,
        recoveries_server,
        waypoint_follower,
        velocity_smoother,
    ])
