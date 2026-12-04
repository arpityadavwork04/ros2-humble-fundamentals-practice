#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist

class TurtleNode(Node):
    def __init__(self):
        super().__init__("turtle_controller") # Standard naming is lowercase
        
        # Publishers and Subscribers
        self.cmd_vel_publisher = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        self.pose_subscriber = self.create_subscription(Pose, "/turtle1/pose", self.pose_callback, 10)
        
        # Timer: This runs the control logic at a steady rate (10Hz)
        self.timer = self.create_timer(0.1, self.control_loop)
        
        self.current_pose = None
        self.get_logger().info("Turtle controller has been started.")

    def pose_callback(self, msg: Pose):
        # We just store the data here; we don't do logic here.
        self.current_pose = msg

    def control_loop(self):
        # Wait until we have received at least one pose message
        if self.current_pose is None:
            return

        msg = Twist()
        
        # Logic: Move forward if we are within certain boundaries
        if self.current_pose.x > 9.0 or self.current_pose.x < 2.0:
            msg.linear.x = 1.0
            msg.angular.z = 1.2  # Turn if hitting a "wall"
        else:
            msg.linear.x = 2.0
            msg.angular.z = 0.0
            
        self.cmd_vel_publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()