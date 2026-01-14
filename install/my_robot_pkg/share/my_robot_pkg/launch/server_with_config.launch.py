from launch import LaunchDescription
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory # to get the path of the package


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="my_robot_pkg",
            executable="action_server",
            name="action_server",
            output="screen",
            parameters=[os.path.join(get_package_share_directory("my_robot_pkg"),"config","my_params.yaml")]
        )
    ])