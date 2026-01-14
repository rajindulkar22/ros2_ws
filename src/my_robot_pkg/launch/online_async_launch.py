import os
from launch import LaunchDescription
from ament_index_python.packages import get_package_share_directory
from launch.actions import DeclareLaunchArgument
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration


def generate_launch_description():

    use_sim_time=LaunchConfiguration("use_sim_time")

# We use the default configuration file provided by slam_toolbox
    slam_params_file= os.path.join(get_package_share_directory("slam_toolbox"),
                                 "config","mapper_params_online_async.yaml")

    use_sim_time_arg= DeclareLaunchArgument(
        "use_sim_time",
        default_value="true",
        description='Use simulation/Gazebo clock'
    )

    start_async_slam_toolbox_node= Node(
        package="slam_toolbox",
        executable="async_slam_toolbox_node",
        name="slam_toolbox",
        output="screen",
        parameters=[{'use_sim_time': use_sim_time}, slam_params_file],
    )

    return LaunchDescription([
        use_sim_time_arg,
        start_async_slam_toolbox_node
    ])




