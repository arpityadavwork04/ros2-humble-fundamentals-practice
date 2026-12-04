import rclpy
from rclpy.node import Node
from example_interfaces.msg import String

class sub1(Node):
    def __init__(self):
        super().__init__("sub_1")
        self.sub=self.create_subscription(String,"topic1",self.sub_start,25)

    def sub_start(self,msg):
        val=msg.data
        self.get_logger().info(val)

def main(args=None):
    rclpy.init(args=args)
    node=sub1()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__=='__main__':
    main()
                    
    