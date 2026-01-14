'''
The Scenario:Your robot is a security guard.
Lidar Rule: If an object is closer than 1.0 meter $rightarrow$ Warning!
Camera Rule: If the camera sees "Darkness" (brightness < 50) $rightarrow$ Warning!
Fusion Logic: If either sensor triggers a warning, the robot must print "STOP ROBOT!"'''
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, LaserScan
from cv_bridge import CvBridge
import cv2
import numpy as np


class FusionNode(Node):
    def __init__(self):
        super().__init__("fusion_node")
        self.bridge=CvBridge()
        self.laser_warning=False # Memory of the last image
        self.camera_warning=False # Memory of the last scan
        self.subscription_image=self.create_subscription(Image,"/camera/image_raw",self.process_image,10)
        self.subscription_scan=self.create_subscription(LaserScan,"/scan",self.process_scan,10)
        self.create_timer(1.0,self.fusion_brain)
        self.get_logger().info("fusion node has been started")

    def process_image(self,msg):
      try:
        #convert image to cv2
        cv_image=self.bridge.imgmsg_to_cv2(msg,"bgr8")
        #calculate average brightness
        brightness=np.mean(cv_image)

        if brightness<50:
            self.get_logger().warn("Darkness detected")
            self.camera_warning=True
        else:
            self.camera_warning=False

      except Exception as e:
        self.get_logger().error(f"Error in processing image {e}")

    def process_scan(self,msg):
        try:
          front_distance=msg.ranges[len(msg.ranges)//2] #middle of the scan Get the front range
          if front_distance<1.0:
            self.get_logger().warn("Object detected in front")
            self.laser_warning=True
          else:
            self.laser_warning=False
        except Exception as e:
          self.get_logger().error(f"Error in processing scan {e}")

    def fusion_brain(self):
        if self.camera_warning or self.laser_warning:
            self.get_logger().warn(f"STOP ROBOT! Camera Warning: {self.camera_warning}, Laser Warning: {self.laser_warning}")
        else:
            self.get_logger().info("All clear")

def main():
    rclpy.init()
    fusion_node=FusionNode()
    rclpy.spin(fusion_node)
    fusion_node.destroy_node()
    rclpy.shutdown()

if  __name__=="__main__":
    main()

    

        
