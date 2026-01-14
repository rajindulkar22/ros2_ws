import os
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    # 1. Define Variables
    use_sim_time = LaunchConfiguration("use_sim_time")
    
    use_sim_time_arg = DeclareLaunchArgument(
        "use_sim_time",
        default_value="true",
        description="Use simulation/Gazebo clock"
    )
    
    wait_time_arg = DeclareLaunchArgument(
        "wait_time",
        default_value="5.0",
        description="Wait time for Gazebo to start"
    )

    pkg_path = get_package_share_directory("my_robot_pkg")

    # 2. Include Simulation (FIXED SYNTAX)
    sim_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_path, "launch", "sim.launch.py")
        ), # <--- Note the comma and closing bracket here!
        launch_arguments={'use_sim_time': use_sim_time}.items()
    )

    # 3. Include Navigation (FIXED SYNTAX)
    nav2_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_path, "launch", "navigation_launch.py")
        ), # <--- Note the comma and closing bracket here!
        launch_arguments={'use_sim_time': use_sim_time}.items()
    )

    # 4. Warehouse Node
    warehouse_node = Node(
        package="my_robot_pkg",
        executable="warehouse_worker",
        name="warehouse_worker",
        output="screen",
        parameters=[
            { 
                "use_sim_time": use_sim_time,
                "wait_time": LaunchConfiguration("wait_time")
            }
        ]
    )

    delayed_warehouse_node = TimerAction(
        period = 8.0,
        actions = [warehouse_node]
    )

    return LaunchDescription([
        use_sim_time_arg,
        wait_time_arg,
        sim_launch,
        nav2_launch,
        delayed_warehouse_node
    ])