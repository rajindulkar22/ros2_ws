from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package="my_robot_pkg",
            executable="robot_node",
            name="robot_node",
            output="screen",
            parameters=[
                {"my_robot_name":"OptimusPrime"}
            ]

        )
    ])