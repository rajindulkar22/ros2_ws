import os
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.parameter_descriptions import ParameterValue
from ament_index_python.packages import get_package_share_directory
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument


def generate_launch_description():
    pkg_name="my_robot_pkg"
    use_sim_time=LaunchConfiguration("use_sim_time")
    use_sim_time_arg= DeclareLaunchArgument(
        "use_sim_time",
        default_value="true",
        description="Use simulation (Gazebo) clock"
    )
    #used to process the xacro file
    model_path=os.path.join(get_package_share_directory(pkg_name),"urdf","my_robot.urdf.xacro")
    robot_description=ParameterValue(Command(['xacro ', model_path]), value_type=str)
    

#start the robot_state_publisher node
    robot_state_publisher=Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        name="robot_state_publisher",
        output="screen",
        parameters=[
        {
            "robot_description": robot_description,
            "use_sim_time": use_sim_time
        }
    ])


## 3. Start Gazebo (The Physics Engine)
    gazebo=IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory("ros_gz_sim"),"launch","gz_sim.launch.py")
        ),
        launch_arguments={
            "gz_args": "-r empty.sdf" 
        }.items()
    )
#4. Spawn the Robot (The Bridge)
    # This node asks Gazebo to create an entity based on the topic data
    spawn_entity=Node(
    package="ros_gz_sim",
    executable="create",
    arguments=[
        "-topic","robot_description",
        "-name","my_robot",
        "-z","0.5"],
    output="screen"
    )
#5. Bridge ros2-gazebo
    bridge= Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            #clock
            '/clock@rosgraph_msgs/msg/Clock[ignition.msgs.Clock',
            #Bridge cmd_vel topic to drive the robot
            "/cmd_vel@geometry_msgs/msg/Twist@ignition.msgs.Twist",
            #bridge joit_states (gazebo to ros ) to see wheel spins Joint States (Gazebo -> ROS)
            "/joint_states@sensor_msgs/msg/JointState@ignition.msgs.Model",
            #Bridge scan topic to see Lidar data Lidar Scan (Gazebo -> ROS)
            "/scan@sensor_msgs/msg/LaserScan@ignition.msgs.LaserScan",
            #Bridge odom
            "/odom@nav_msgs/msg/Odometry[ignition.msgs.Odometry",
            #Bridge tf
            "/tf@tf2_msgs/msg/TFMessage[ignition.msgs.Pose_V",
            #Bridge camera topic to see camera data (gazebo --> ros)
            "/camera/image_raw@sensor_msgs/msg/Image@ignition.msgs.Image",
            #Bridge camera_info topic to see camera info (gazebo --> ros) good for rviz
            "/camera/camera_info@sensor_msgs/msg/CameraInfo@ignition.msgs.CameraInfo"

        ], 
        output="screen"
    )
#6. Start RViz
    rviz_config=os.path.join(get_package_share_directory(pkg_name),"rviz","view_bot.rviz")
    rviz=Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        arguments=["-d", rviz_config], ## '-d' means 'load description/config file'
        output="screen"
    )

    
    

    return LaunchDescription([
        use_sim_time_arg,
        robot_state_publisher,
        gazebo,
        spawn_entity,
        bridge,
        rviz,
    ])
