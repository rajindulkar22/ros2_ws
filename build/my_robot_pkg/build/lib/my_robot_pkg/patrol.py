import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose #for action client
from geometry_msgs.msg import PoseStamped #for goal pose


class PatrolNode(Node):
    def __init__(self):
        super().__init__("patrol_node")
        self.action_client=ActionClient(self,NavigateToPose,"navigate_to_pose")
        self.action_client.wait_for_server()

    def send_goal(self,x_target, y_target):
        goal_msg=NavigateToPose.Goal() #create the goal msg
        #navigation requires a posestamped (pose+ time/frame)
        goal_msg.pose.header.frame_id="map"
        goal_msg.pose.header.stamp=self.get_clock().now().to_msg()
        goal_msg.pose.pose.position.x=x_target
        goal_msg.pose.pose.position.y=y_target
        goal_msg.pose.pose.orientation.w=1.0
        goal_msg.pose.pose.orientation.z=0.0

        self.action_client.wait_for_server()
        self.get_logger().info(f"Navigating to {x_target} {y_target}")
# This sends the goal AND tells ROS which function to call when feedback arrives
        self.send_goal_future = self.action_client.send_goal_async(goal_msg)
        self.send_goal_future.add_done_callback(self.goal_response_callback)
#This function runs immediately after the Server decides whether to accept or reject the goal.
    def goal_response_callback(self,send_goal_future):
        goal_handle=send_goal_future.result()
        if not goal_handle.accepted:
            self.get_logger().info("goal_rejected")
            return
        self.get_logger().info("accepted")
        self.future=goal_handle.get_result_async()
        self.future.add_done_callback(self.result_callback)

    def result_callback(self,future):
        result=future.result().result
        self.get_logger().info(f"Goal Succeeded! Total Distance: {result}")
        rclpy.shutdown()
        
def main(args=None):
    rclpy.init(args=args)
    patrol=PatrolNode()
    patrol.send_goal(2.0,0.0)
    rclpy.spin(patrol)
    patrol.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()






