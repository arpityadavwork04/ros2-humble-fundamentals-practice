#!/usr/bin/python3
import rclpy
from rclpy.node import Node
class rosclass(Node):
    def __init__(self):
        super().__init__("xyz")
        print("Hii")


def main(args=None):
    rclpy.init(args=args)
    node1=rosclass
    rclpy.spin(node1)
    rclpy.shutdown()

if __name__ == "__main__":
    main()