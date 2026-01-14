import os
from launch import LaunchDescription
from ament_index_python.packages import get_package_share_directory
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    # 1. Configuration
    use_sim_time = LaunchConfiguration("use_sim_time")
    
    use_sim_time_arg = DeclareLaunchArgument(
        "use_sim_time",
        default_value="true",
        description="Use simulation/Gazebo clock"
    )

    # 2. Directories
    my_pkg_dir = get_package_share_directory('my_robot_pkg')
    nav2_bringup_dir = get_package_share_directory('nav2_bringup')

    # 3. Paths to YOUR files
    map_path = os.path.join(my_pkg_dir, "maps", "my_first_map.yaml")
    params_path = os.path.join(my_pkg_dir, "config", "nav2_params.yaml")

    # 4. Include the Official Nav2 Bringup Launch
    # We use 'bringup_launch.py' because it includes AMCL and Map Server too.
    # This automatically starts AMCL, Map Server, Planner, Controller, BT, etc
    nav2_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(nav2_bringup_dir, "launch", "bringup_launch.py")
        ),
        launch_arguments={
            "map": map_path,
            "use_sim_time": use_sim_time,
            "params_file": params_path,
            "autostart": 'true'
        }.items()
    )

    return LaunchDescription([
        use_sim_time_arg,
        nav2_launch
    ])