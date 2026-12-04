#!/usr/bin/python3
import rclpy
from rclpy.node import Node

def main(args=None):
    rclpy.init(args=args)
    node1=Node
    node2=Node
    print("Hii I Have 2 Node")
    rclpy.spin(node1)
    rclpy.spin(node2)
    rclpy.destroy_node()
    rclpy.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()
