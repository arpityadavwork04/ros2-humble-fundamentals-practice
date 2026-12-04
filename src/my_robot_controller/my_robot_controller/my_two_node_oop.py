#!/usr/bin/python3
import rclpy
from rclpy.node import Node

class class1:
    def __init__(self):
        super().__init__("node1")
        self.node1=Node("node2")
        print("Hii I Am Node With OOPS")

def main(args=None):
    rclpy.init(args=args)
    node1=class1()
    try:
        rclpy.spin(node1)
    finally:
        rclpy.destroy_node()
        rclpy.shutdown()


if __name__=="__main__":
    main()