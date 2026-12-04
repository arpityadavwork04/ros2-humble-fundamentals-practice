import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
import serial


class ServoController(Node):

    def __init__(self):
        super().__init__('servo_controller')

        self.servo = serial.Serial(
            '/dev/ttyACM0',
            115200,
            timeout=1
        )

        self.subscription = self.create_subscription(
            Int32,
            '/servo_angle',
            self.servo_callback,
            10
        )

        self.get_logger().info('Servo Controller started')


    def servo_callback(self, msg):

        angle = msg.data

        if 0 <= angle <= 180:
            command = str(angle) + '\n'
            self.servo.write(command.encode())
            self.get_logger().info(
                f'Sent angle: {angle}'
            )

        else:
            self.get_logger().warn(
                f'Invalid angle: {angle}'
            )


def main(args=None):
    rclpy.init(args=args)
    node = ServoController()
    rclpy.spin(node)
    node.servo.close()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()