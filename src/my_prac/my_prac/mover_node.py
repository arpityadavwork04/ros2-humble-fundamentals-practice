#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class mover(Node):
    def __init__(self):
        super().__init__("mover_node")

        self.cmd_vel_pub=self.create_publisher(Twist,"/cmd_vel",10)
        self.counter = 0
        self.timer=self.create_timer(1.0,self.timer_callback)

    def timer_callback(self):
        msg=Twist()

        if self.counter<3:
            msg.linear.x=0.2
            self.get_logger().info("Forward")

        elif self.counter<6:
            msg.linear.x=-0.2
            self.get_logger().info("Backward")

        else:
            self.counter=0
            return 
               
        self.cmd_vel_pub.publish(msg)
        self.counter+=1

def main(args=None):
    rclpy.init(args=args)
    node=mover()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__=='__main__':
    main()