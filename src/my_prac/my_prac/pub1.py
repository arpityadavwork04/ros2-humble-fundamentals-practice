import rclpy
from rclpy.node import Node
from example_interfaces.msg import String

class my_pub(Node):
    def __init__(self):
        super().__init__("pub_1")
        self.pub=self.create_publisher(String,"topic1",25)
        self.timer=self.create_timer(1.0,self.pub_start)
        ## self.pub_start() ye yaha nahi ayega kyu ki pub call karega khud isko manual nahi karna h

    def pub_start(self):
        msg=String()
        msg.data="Hey I Am Pub"
        self.pub.publish(msg)
        self.get_logger().info(msg.data)
def main(args=None):
    rclpy.init(args=args)
    node=my_pub()
    rclpy.spin(node) 
    rclpy.shutdown()

if __name__=='__main__':
    main()
