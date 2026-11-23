import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import mediapipe as mp
mp_hands = mp.solutions.hands
from aisd_msgs.msg import Hand


class Hands(Node):

    def __init__(self):
        super().__init__('hands')
        self.subscription = self.create_subscription(Image, 'video_frames', self.listener_callback, 10)#subscribe to camera frames from image_publisher
        self.subscription#keep a reference so it isn't flagged as unused
        self.br = CvBridge()#converter between ros and opencv images
        self.hand_publisher = self.create_publisher(Hand, 'cmd_hand', 10)

    def listener_callback(self, msg):
        image = self.br.imgmsg_to_cv2(msg)#convert the ros image into an opencv image
        PINKY_FINGER_TIP = 20
        INDEX_FINGER_TIP = 8

        with mp_hands.Hands(
                model_complexity=0,
                min_detection_confidence=0.5,
                min_tracking_confidence=0.5) as myhands:
            image.flags.writeable = False#read only so mediapipe can use it without copying
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)#opencv uses bgr, mediapipe expects rgb
            results = myhands.process(image)#run hand detection on the frame

            if results.multi_hand_landmarks:#hand was found
                msg = Hand()#new hand message to fill in
                msg.xpinky = results.multi_hand_landmarks[0].landmark[PINKY_FINGER_TIP].x#x of pinky tip0=left 1=right
                msg.xindex = results.multi_hand_landmarks[0].landmark[INDEX_FINGER_TIP].x
                if self.hand_publisher.get_subscription_count() > 0:#only publish if a node is listening
                    self.hand_publisher.publish(msg)#send hand position on 'cmd_hand'
                else:
                    self.get_logger().info('waiting for subcriber')#nobody listening yet


def main(args=None):
    rclpy.init(args=args)
    hands = Hands()
    rclpy.spin(hands)
    hands.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
