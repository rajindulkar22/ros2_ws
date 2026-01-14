import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
from my_robot_interfaces.srv import ResetRobot

class ObstacleAvoidance(Node):
    def __init__(self):
        super().__init__("obstacle_avoidance")
        self.publisher=self.create_publisher(Twist,"/cmd_vel",10)
        self.subscription=self.create_subscription(LaserScan,"/scan",self.process_scan,10)
        self.state= "FORWARD"
        self.create_timer(0.05,self.timer_callback)
        self.get_logger().info("obstacle avoidance node has been started")
    
    def process_scan(self,msg):
        try:
            front_distance=msg.ranges[len(msg.ranges)//2] #middle of the scan Get the front range

            if front_distance < 2.0:
                self.state = "TURNING"
            else:
                self.state = "FORWARD"

        except Exception as e:
            self.get_logger().error(f"Error in processing scan {e}")
    
    def timer_callback(self):
        msg = Twist()
        if self.state=="FORWARD":
            msg.linear.x=0.3 #move forward linear velocity
            msg.angular.z=0.0 #no angular velocity
        elif self.state=="TURNING":
            msg.linear.x=0.0 #stop linear velocity
            msg.angular.z = 1.0 #rotate angular velocity
        self.publisher.publish(msg)
        #self.get_logger().info(f"State: {self.state}")

def main():
    rclpy.init()
    obstacle_avoidance=ObstacleAvoidance()
    rclpy.spin(obstacle_avoidance)
    obstacle_avoidance.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()


    
