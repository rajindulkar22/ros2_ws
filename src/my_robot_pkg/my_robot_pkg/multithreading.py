import rclpy
from rclpy.node import Node
import time

#New import for multithreading
from rclpy.executors import MultiThreadedExecutor
from rclpy.callback_groups import ReentrantCallbackGroup


class MultiThreadedNode(Node):
    def __init__(self):
        super().__init__("multi_threaded_node")
        # 1. Create a Callback Group
        # "Reentrant" means: "Allow multiple threads to enter these functions at once."
        self.callback_group = ReentrantCallbackGroup()

        # 2. The Slow Worker (Runs every 5 seconds)
        # notice: callback_group=self.my_callback_group
        self.slow_timer =self.create_timer(
            5.0,self.heavy_calculation,
            callback_group=self.callback_group
        )
        # 3. The Fast Heartbeat (Runs every 0.5 seconds)
        # notice: callback_group=self.my_callback_group

        self.fast_timer=self.create_timer(
            0.5,self.fast_heartbeat,
            callback_group=self.callback_group
        )

    def heavy_calculation(self):
        self.get_logger().info("Heavy calculation is running...")
        # This simulates a frozen computer (blocking code)
        '''
        Normally, time.sleep(3.0) freezes the entire program.
         Nothing else can run. But because we used MultiThreadedExecutor and ReentrantCallbackGroup,
          ROS 2 spawned a second worker to keep the heartbeat alive while the first worker was sleeping.'''
        time.sleep(3)
        self.get_logger().info("Heavy calculation is finished.")

    def fast_heartbeat(self):
        self.get_logger().info("Heartbeat")

def main(args=None):
    rclpy.init(args=args)
    node=MultiThreadedNode()
    # NEW WAY (Multi Threaded):
    executor=MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    finally:
        executor.shutdown()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()