import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    pkg_nav2_bringup = get_package_share_directory('nav2_bringup')
    pkg_ros2_autonomous_nav = get_package_share_directory('ros2_autonomous_nav')
    
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    map_yaml = LaunchConfiguration('map', default=os.path.join(os.path.expanduser('~'), 'map.yaml'))
    params_file = LaunchConfiguration('params_file', default=os.path.join(pkg_ros2_autonomous_nav, 'config', 'nav2_params.yaml'))

    nav2_cmd = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_nav2_bringup, 'launch', 'bringup_launch.py')
        ),
        launch_arguments={
            'use_sim_time': use_sim_time,
            'map': map_yaml,
            'params_file': params_file
        }.items()
    )

    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='true'),
        DeclareLaunchArgument('map', default_value=os.path.join(os.path.expanduser('~'), 'map.yaml')),
        DeclareLaunchArgument('params_file', default_value=os.path.join(pkg_ros2_autonomous_nav, 'config', 'nav2_params.yaml')),
        nav2_cmd
    ])
