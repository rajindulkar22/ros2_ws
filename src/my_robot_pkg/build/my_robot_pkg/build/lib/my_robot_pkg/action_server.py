import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from my_robot_interfaces.action import MapsRobot
import time

class ActionServerNode(Node):
    def __init__(self):
        super().__init__("action_server_node")
        self.action_server=ActionServer(self,MapsRobot,"navigate_to_target",self.execute_callback)
        self.declare_parameter("robot_speed",1.0) 
        self.get_logger().info("Action Server Started")

    def execute_callback(self,goal_handle):
        self.get_logger().info("goal recieved %d" %goal_handle.request.target_x)
        self.get_logger().info("goal recieved %d" %goal_handle.request.target_y)
        feedback_msg=MapsRobot.Feedback()

        for i in range(1,8):
            feedback_msg.current_distance_to_target=float(i)
            self.get_logger().info("current distance to target %f" %feedback_msg.current_distance_to_target)
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1.0/self.get_parameter("robot_speed").value)

        goal_handle.succeed()
        result_msg=MapsRobot.Result()
        result_msg.distance_traveled=7.0
        return result_msg

def main():
    rclpy.init()
    action_server_node=ActionServerNode()
    rclpy.spin(action_server_node)
    action_server_node.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()
    

        
        

    





    
