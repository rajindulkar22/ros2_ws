'''🎯 Day 8 Challenge: The Configurable Node
Create a node that has a parameter called my_robot_name and prints it.

Requirements:

Declare the Parameter: Inside __init__, you must tell ROS this parameter exists.

Python

self.declare_parameter('my_robot_name', 'DefaultBot') 
Read the Parameter: Get the value.

Python

my_param = self.get_parameter('my_robot_name').get_parameter_value().string_value
Use a Timer: Create a timer (every 1 second) that prints: "Hello, I am <my_param>"

Goal:

Run the node. It should say: Hello, I am DefaultBot.

Without stopping the node, go to a second terminal and change the name:

Bash

ros2 param set /your_node_name my_robot_name "OptimusPrime"
The node should immediately start printing: Hello, I am OptimusPrime.

Give it a try! This is how you make robots that are easy to tune.'''


import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class parameternode(Node):
    def __init__(self):
        super().__init__("robot_node")
        self.counter=0
        self.declare_parameter("my_robot_name","defaultbot")
        self.timer=self.create_timer(5.0,self.timer_callback)

    def timer_callback(self):
        self.my_param=self.get_parameter("my_robot_name").get_parameter_value().string_value
        self.get_logger().info(f"Hello, i am {self.my_param}")
        self.counter+=1


def main():
    rclpy.init()
    robot_node=parameternode()
    rclpy.spin(robot_node)
    robot_node.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()
