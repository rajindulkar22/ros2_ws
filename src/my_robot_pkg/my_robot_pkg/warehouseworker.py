import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose
from geometry_msgs.msg import PoseStamped
from action_msgs.msg import GoalStatus

class warehouseWorkerNode(Node):
    def __init__(self):
        super().__init__("warehouse_worker_node")
        self.shelf_location=(2.0, 2.0)
        self.shipping_location=(0.0, 0.0)
        self.state="driving_to_shelf"
        self.action_client=ActionClient(self,NavigateToPose,"navigate_to_pose")
        self.action_client.wait_for_server()
        self.send_goal()
    

    def send_goal(self):
        if self.state=="driving_to_shelf":
            target_x,target_y=self.shelf_location
            self.get_logger().info(f"Driving to shelf at ({target_x},{target_y})")
        elif self.state=="driving_to_shipping":
            target_x,target_y=self.shipping_location
            self.get_logger().info(f"Driving to shipping at ({target_x},{target_y})")

        else:
            return

        goal_msg=NavigateToPose.Goal()
        goal_msg.pose.header.frame_id="map" #telling the robot to navigate to the map frame
        goal_msg.pose.header.stamp=self.get_clock().now().to_msg() #telling the robot to navigate to the current time
        goal_msg.pose.pose.position.x= target_x
        goal_msg.pose.pose.position.y=target_y
        goal_msg.pose.pose.orientation.w=1.0
        goal_msg.pose.pose.orientation.z=0.0
        self.send_goal_future=self.action_client.send_goal_async(goal_msg,feedback_callback=self.feedback_callback)
        self.send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self,send_goal_future):
        goal_handle=send_goal_future.result()
        if not goal_handle.accepted:
            self.get_logger().info("Goal rejected")
            return
        self.get_logger().info("Goal accepted")
        self.future=goal_handle.get_result_async()
        self.future.add_done_callback(self.result_callback)

    def result_callback(self,future):
        status=future.result().status
        if self.state=="driving_to_shelf" and status==GoalStatus.STATUS_SUCCEEDED:
            self.get_logger().info("Arrived at Shelf. Loading...")
            self.state="loading_package"
            self.send_goal()
        elif self.state=="driving_to_shipping" and status==GoalStatus.STATUS_SUCCEEDED:
            self.get_logger().info("Arrived at Shipping. Unloading...")
            self.state="unloading_package"
            self.send_goal()
        self.get_logger().info("starting 5 sec timmer")
        self.wait_timer=self.create_timer(5.0,self.timer_callback)

    def timer_callback(self):
        self.wait_timer.cancel()
        if self.state=="loading_package":
            self.get_logger().info("Loaded! Going to Shipping.")
            self.state="driving_to_shipping"
        elif self.state=="unloading_package":
            self.get_logger().info("Unloaded! Going back to Shelf.")
            self.state="driving_to_shelf"
        self.send_goal()


    def feedback_callback(self,feedback_msg):
        feedback=feedback_msg.feedback
        #self.get_logger().info(f"Feedback: {feedback.distance_remaining}")
def main(args=None):
    rclpy.init(args=args)
    warehouse_worker=warehouseWorkerNode()
    rclpy.spin(warehouse_worker)
    warehouse_worker.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()


        
       