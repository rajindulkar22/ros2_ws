import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from my_robot_interfaces.action import MapsRobot


class ActionclientNode(Node):
    def __init__(self):
        super().__init__("action_client_node")
        self.action_client=ActionClient(self,MapsRobot,"navigate_to_target")
        self.action_client.wait_for_server()

        self.goal = MapsRobot.Goal()
        self.goal.target_x=10.0
        self.goal.target_y=20.0
        # This sends the goal AND tells ROS which function to call when feedback arrives
        self.future=self.action_client.send_goal_async(self.goal, feedback_callback=self.feedback_callback)
        self.future.add_done_callback(self.goal_response_callback)

#This function runs immediately after the Server decides whether to accept or reject the goal.
    def goal_response_callback(self,future):
        goal_handle=future.result()
        if not goal_handle.accepted:
            self.get_logger().info("Goal rejected")
            return
        self.get_logger().info("accepted")
        self.future=goal_handle.get_result_async()
        self.future.add_done_callback(self.result_callback)

    def result_callback(self, future):
        result=future.result().result.distance_traveled
        self.get_logger().info(f"Goal Succeeded! Total Distance: {result}")
        rclpy.shutdown()

    def feedback_callback(self,feedback_msg):
        self.get_logger().info("Feedback: %f" %feedback_msg.feedback.current_distance_to_target)

def main():
    rclpy.init()
    action_client_node=ActionclientNode()
    rclpy.spin(action_client_node)

if __name__=="__main__":
    main()





