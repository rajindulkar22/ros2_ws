from launch  import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    robot_pub=Node(
        executable="robot_node_2",
        package="my_robot_pkg",
        name="robot_node_2",
        output="screen",

    )
    
    robot_sub=Node(
        executable="robot_node_3",
        package="my_robot_pkg",
        name="robot_node_3",
        output="screen",

    )
    

    return LaunchDescription([
        robot_pub,
        robot_sub
    ])