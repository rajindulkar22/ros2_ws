import rclpy
from rclpy.node import Node
from my_robot_interfaces.msg import TargetCoordinates
import random

class Robotnode2(Node):
    def __init__(self):
        super().__init__("robot_node_2")
        self.counter=0
        self.publisher=self.create_publisher(TargetCoordinates,"target_coordinates",10)
        self.create_timer(1.0,self.timer_callback)

    def timer_callback(self):
        msg=TargetCoordinates() #create a message object
        msg.label="kitchen"
        msg.x=random.uniform(0,10)
        msg.y=random.uniform(0,10)
        self.publisher.publish(msg)
        self.counter+=1

def main():
    rclpy.init()
    robot_node_2=Robotnode2()
    rclpy.spin(robot_node_2)
    robot_node_2.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()

        
