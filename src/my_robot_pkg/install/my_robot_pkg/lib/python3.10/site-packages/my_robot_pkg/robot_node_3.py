import math
import rclpy
from rclpy.node import Node
from my_robot_interfaces.msg import TargetCoordinates
import random


class Robotnode3(Node):
    def __init__(self):
        super().__init__("robot_node_3")
        self.counter=0
        self.subscriber=self.create_subscription(TargetCoordinates,"target_coordinates",self.subscriber_callback,10)
        
    def subscriber_callback(self,msg):
        self.get_logger().info(f"Deteted {msg.label} at distance {math.sqrt(msg.x**2+msg.y**2)}")



def main():
    rclpy.init()
    robot_node_3=Robotnode3()
    rclpy.spin(robot_node_3)
    robot_node_3.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()


    
