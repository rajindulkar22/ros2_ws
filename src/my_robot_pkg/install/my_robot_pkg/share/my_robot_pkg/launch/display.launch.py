import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    pkg_name="my_robot_pkg"
    model_path=os.path.join(get_package_share_directory(pkg_name),"urdf","my_robot.urdf.xacro")
    robot_description=ParameterValue(Command(['xacro ', model_path]), value_type=str)
 # 3. The Robot State Publisher Node
# It publishes the static transforms AND the geometry (shapes
    robot_state_publisher=Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        name="robot_state_publisher",
        output="screen",
        parameters=[
            {
             "robot_description": robot_description
            }
        ])

    joint_state_publisher=Node(
        package="joint_state_publisher_gui",
        executable="joint_state_publisher_gui",
        name = "joint_state_publisher_gui",
        output="screen"

    )

    rviz2=Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output="screen"
    )
    return LaunchDescription([
        robot_state_publisher,
        joint_state_publisher,
        rviz2
    ])
        
