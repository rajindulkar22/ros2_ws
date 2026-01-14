import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose #for action client navigate_to_pose is a built-in action server in nav2
from geometry_msgs.msg import PoseStamped #for goal pose
from action_msgs.msg import GoalStatus

class EmergencyStopNode(Node):
    def __init__(self):
        super().__init__("emergency_stop_node")
        self.declare_parameter("waypoint_x",[2.0,2.0,-2.0,-2.0,2.0])
        self.declare_parameter("waypoint_y",[0.0,2.0,2.0,-2.0,-2.0])
        self.declare_parameter("wait_time",5.0)
        x_list=self.get_parameter("waypoint_x").get_parameter_value().double_array_value
        y_list=self.get_parameter("waypoint_y").get_parameter_value().double_array_value
        self.wait_time=self.get_parameter("wait_time").get_parameter_value().double_value
        #zip the x and y list to create a list of tuples
        self.waypoint=list(zip(x_list,y_list)) #create a list of tuples
        self.current_index = 0
        self.action_client=ActionClient(self,NavigateToPose,"navigate_to_pose")
        self.action_client.wait_for_server()
        # KICKSTART: We must trigger the first move here!
        self.send_goal()

    def send_goal(self):
        x_target,y_target=self.waypoint[self.current_index]
        goal_msg=NavigateToPose.Goal() #create the goal msg
        #navigation requires a posestamped (pose+ time/frame)
        goal_msg.pose.header.frame_id="map" #telling the robot to navigate to the map frame
        goal_msg.pose.header.stamp=self.get_clock().now().to_msg() #telling the robot to navigate to the current time
        goal_msg.pose.pose.position.x=x_target
        goal_msg.pose.pose.position.y=y_target
        goal_msg.pose.pose.orientation.w=1.0
        goal_msg.pose.pose.orientation.z=0.0
        self.action_client.wait_for_server()
        self.get_logger().info(f"Navigating to {self.current_index} :({x_target},{y_target})")
# This sends the goal AND tells ROS which function to call when feedback arrives
        self.send_goal_future = self.action_client.send_goal_async(goal_msg,feedback_callback=self.feedback_callback)
        self.send_goal_future.add_done_callback(self.goal_response_callback)
#This function runs immediately after the Server decides whether to accept or reject the goal.
    def goal_response_callback(self,send_goal_future):
        self.goal_handle=send_goal_future.result()
        if not self.goal_handle.accepted:
            self.get_logger().info("goal_rejected")
            return
        self.get_logger().info("accepted")
        self.future=self.goal_handle.get_result_async()
        self.future.add_done_callback(self.result_callback)

    def result_callback(self,future):
        result=future.result()
        status=result.status
        if status==GoalStatus.STATUS_CANCELED:
            self.get_logger().info("Goal Cancelled")
        elif status==GoalStatus.STATUS_ABORTED:
            self.get_logger().info("Goal Aborted")
        elif status==GoalStatus.STATUS_SUCCEEDED:
            self.get_logger().info("Goal Succeeded")
        self.get_logger().info(f"Target reached .scanning for 5 seconds")
        self.wait_timer=self.create_timer(self.wait_time,self.timer_callback)
    
    def timer_callback(self):
        self.wait_timer.cancel()
        self.current_index=self.current_index+1
        if self.current_index>=len(self.waypoint):
            self.current_index=0
        self.send_goal()

    def feedback_callback(self,feedback_msg):
        # The actual data is inside 'feedback_msg.feedback'
        feedback=feedback_msg.feedback
        if self.current_index==1 and feedback.distance_remaining<1:
            self.goal_handle.cancel_goal_async()
            self.get_logger().info("Goal Cancelled")
        self.get_logger().info(f"Feedback: {feedback.distance_remaining}")
  
def main(args=None):
    rclpy.init(args=args)
    emergency_stop=EmergencyStopNode()
    try:
        rclpy.spin(emergency_stop)
    except KeyboardInterrupt:
        pass
    emergency_stop.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()






