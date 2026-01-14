import os
from launch import LaunchDescription
from ament_index_python.packages import get_package_share_directory
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():

    #get the path to your map
    map_path=os.path.join(get_package_share_directory("my_robot_pkg"), "maps", "my_first_map.yaml")

    use_sim_time = LaunchConfiguration("use_sim_time")

    use_sim_time_arg = DeclareLaunchArgument(
        "use_sim_time",
        default_value="true",
        description="Use simulation/Gazebo clock"
    )
#define map server node
    map_server_node = Node(
        package="nav2_map_server",
        executable="map_server",
        name="map_server",
        output="screen",
        parameters=[{
            "use_sim_time" : use_sim_time,
            "yaml_filename" : map_path
        }]
    )

    #define the amcl node
    amcl_node = Node(
        package="nav2_amcl",
        executable="amcl",
        name='amcl',
        output="screen",
        parameters=[{
            "use_sim_time" : use_sim_time
        }]
    )


    #difine the lifecycle manager node
    lifecycle_manager_node = Node(
        package="nav2_lifecycle_manager",
        executable="lifecycle_manager",
        name="lifecycle_manager_localization",
        output="screen",
        parameters=[{
            "use_sim_time": use_sim_time,
            "autostart": True,
            "node_names": ["map_server", "amcl"]
        }]
    )


    return LaunchDescription([
        use_sim_time_arg,
        map_server_node,
        amcl_node,
        lifecycle_manager_node
        
    ])