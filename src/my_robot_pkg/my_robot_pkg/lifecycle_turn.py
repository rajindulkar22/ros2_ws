import rclpy
from rclpy.lifecycle import Node, State, TransitionCallbackReturn
from geometry_msgs.msg import Twist
from rclpy.timer import Timer



class LifecycleTurn(Node):
    def __init__(self):
        super().__init__("lifecycle_turn")
        self.get_logger().info("IN STATE: Unconfigured")

    def on_configure(self, state: State) -> TransitionCallbackReturn:
        self.get_logger().info("configuring..")
        self.cmd_vel_publisher=self.create_publisher(Twist,"/cmd_vel",10)
        self.timer=self.create_timer(0.5,self.timer_callback) #0.5 second timer
        self.timer.cancel() #cancel timer immediately
        self.get_logger().info("IN STATE: Configured waiting for activation")
        return TransitionCallbackReturn.SUCCESS

    def on_shutdown(self, state: State) -> TransitionCallbackReturn:
        self.get_logger().info("shutting down..")
        return TransitionCallbackReturn.SUCCESS
        
    def on_cleanup(self, state: State) -> TransitionCallbackReturn:
        self.get_logger().info("cleaning up..")
        # Step 4: Destroy pointers (Free memory)
        self.destroy_timer(self.timer)
        self.destroy_publisher(self.cmd_vel_publisher)
        return TransitionCallbackReturn.SUCCESS

    def on_activate(self, state: State) -> TransitionCallbackReturn:
        self.get_logger().info("activating..")
        # We MUST call the super() method to enable lifecycle publishers
        self.timer.reset() #start the timer
        return super().on_activate(state)

    def on_deactivate(self,state: State) -> TransitionCallbackReturn:
        self.get_logger().info("deactivating..")
        self.timer.cancel()
        stop_msg=Twist()
        stop_msg.linear.x=0.0
        stop_msg.angular.z=0.0
        self.cmd_vel_publisher.publish(stop_msg)
        return super().on_deactivate(state)

    def timer_callback(self):
        msg=Twist()
        msg.linear.x=0.0
        msg.angular.z=0.5
        self.cmd_vel_publisher.publish(msg)
def main():
    rclpy.init()
    lifecycle_turn=LifecycleTurn()
    rclpy.spin(lifecycle_turn)
    lifecycle_turn.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()