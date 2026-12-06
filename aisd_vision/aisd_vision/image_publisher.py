import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge
import cv2


class ImagePublisher(Node):

    def __init__(self):
        super().__init__('image_publisher')#name this node 'image_publisher'
        self.publisher_ = self.create_publisher(Image, 'video_frames', 10)#publish images on videoframes queue of 10
        timer_period = 0.1
        self.timer = self.create_timer(timer_period, self.timer_callback)#callback
        self.cap = cv2.VideoCapture('http://10.70.149.229:4747/video')#phone cam
	#self.cap = cv2.VideoCapture(0) 
        self.br = CvBridge()#converter from opencv to ros images

    def timer_callback(self):
        ret, frame = self.cap.read()
        if ret == True:
            self.publisher_.publish(self.br.cv2_to_imgmsg(frame))


def main(args=None):
    rclpy.init(args=args)
    image_publisher = ImagePublisher()
    rclpy.spin(image_publisher)
    image_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
