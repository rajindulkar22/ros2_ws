'''You are building a node that needs memory (to store coordinate data)
 and an ear (to listen to the broadcast).
  Every second, it checks its memory to see if it knows where the laser_frame is relative to base_link.'''
'''
🧩 The Concept
You are building a node that needs memory (to store coordinate data) and an ear (to listen to the broadcast). Every second, it checks its memory to see if it knows where the laser_frame is relative to base_link.

1. The Imports
You need your standard ROS 2 imports, plus three specific tools from the tf2_ros library:

Buffer: The object that stores the history of coordinates.

TransformListener: The object that subscribes to /tf and fills the Buffer.

TransformException: To handle errors (like "I don't see that frame yet").

2. The Setup (__init__)
You need to set up three things here:

The Buffer: Initialize it with no arguments.

The Listener: Initialize it.

Hint: It requires two arguments: (the_buffer_you_just_made, self).

The Timer: Create a standard timer (1.0 second) to run your check loop.

3. The Logic (on_timer_callback)
This is the tricky part. You need to ask the buffer for the math.

The "Ask" Command: You will use self.buffer.lookup_transform(...). It needs three arguments:

Target Frame: The reference point (e.g., 'base_link').

Source Frame: The object you are tracking (e.g., 'laser_frame').

Time: When do you want to know the position?

Hint: Use rclpy.time.Time() to ask for the "latest available" transform.

The Safety Net (Try/Except): TF lookups can fail (e.g., if the publisher hasn't started yet).

Wrap your lookup code in a try: block.

Use except TransformException as ex: to catch errors and log a warning instead of crashing.

Reading the Data: If the lookup succeeds, it returns a "TransformStamped" object.

The data is hidden deep inside: variable.transform.translation.x.

Give it a shot! If you get stuck on the specific syntax for lookup_transform, just ask.'''

import rclpy
from rclpy.node import Node
from tf2_ros import Buffer, TransformListener, TransformException, TransformStamped


class FrameListener(Node):
    def __init__(self):
        super().__init__("frame_listener")
        self.buffer=Buffer()
        self.transform_listener=TransformListener(self.buffer,self)
        self.create_timer(1.0, self.timer_callback)
    def timer_callback(self):
        try:
            t=self.buffer.lookup_transform("base_link","laser_frame",rclpy.time.Time())
            x=t.transform.translation.x #x coordinate of the laser frame
            y=t.transform.translation.y #y coordinate of the laser frame
            self.get_logger().info(f"Found Laser Frame! It is at x={x}, y={y}")
        except TransformException as ex:
            self.get_logger().warn(f"{ex}")
            return
def main():
    rclpy.init()
    frame_listener=FrameListener()
    rclpy.spin(frame_listener)
    frame_listener.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()