import rclpy
from rclpy.node import Node
from aisd_msgs.msg import Hand
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import mediapipe as mp
mp_hands = mp.solutions.hands
class Move(Node):
    def __init__(self):
        super().__init__('move')
        self.subscription = self.create_subscription(Hand, 'cmd_hand', self.listener_callback, 10)#subscribe
        self.subscription
        self.vel_publisher = self.create_publisher(Twist, 'cmd_vel', 10)#publish commands

    def listener_callback(self, msg):
        angle = 0.0
        linear = 0.0



        if msg.xindex > 0.55:#index finger =right side
            self.get_logger().info('right', throttle_duration_sec=1.0)
            angle = -1.0#negative angular z turns right
        elif msg.xindex < 0.45:#index finger =left side
            self.get_logger().info('left', throttle_duration_sec=1.0)
            angle = 1.0#positive angular z turns left


        else:#index finger is in the middle
            angle = 0.0#don't turn

        if msg.xindex > msg.xpinky:#index tip is to the right of the pinky tip
            self.get_logger().info('come', throttle_duration_sec=1.0)
            linear = 3.0
        else:
            self.get_logger().info('stay', throttle_duration_sec=1.0)
            linear = 0.0

        twist = Twist()
        twist.linear.x = linear#forward speed
        twist.angular.z = angle#turning speed
        if self.vel_publisher.get_subscription_count() > 0:#only if something is listening to cmd_vel
            self.vel_publisher.publish(twist)#send the velocity command
        else:
            self.get_logger().info('waiting for subcriber')


def main(args=None):
    rclpy.init(args=args)
    move = Move()
    rclpy.spin(move)
    move.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
