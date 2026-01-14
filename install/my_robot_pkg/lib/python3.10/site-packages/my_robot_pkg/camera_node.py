import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
#from rclpy.qos import qos_profile_sensor_data
import cv2

class CameraNode(Node):
    def __init__(self):
        super().__init__("camera_node")
        self.create_subscription(Image,"/camera/image_raw",self.process_image,10)
        self.bridge=CvBridge()
        self.get_logger().info("Camera Node has been started")

    def process_image(self,msg):
        try:
            cv_image=self.bridge.imgmsg_to_cv2(msg,"bgr8")
            cv2.circle(cv_image,(100,100),30,(0,255,0),3)
            cv2.imshow("image",cv_image)
            cv2.waitKey(1)

        except:
            self.get_logger().error("Error in processing image")

def main():
    rclpy.init()
    camera_node=CameraNode()
    rclpy.spin(camera_node)
    camera_node.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()

    
