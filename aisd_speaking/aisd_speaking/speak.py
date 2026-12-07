import io
from gtts import gTTS
from pydub import AudioSegment
from pydub.playback import play
from aisd_msgs.srv import Speak

import rclpy
from rclpy.node import Node

class SpeakService(Node):

    def __init__(self):
        super().__init__('speak')
        self.srv = self.create_service(Speak, 'speak', self.speak_callback)

    def speak_callback(self, request, response):#runs every time a client calls the 'speak' service request is the words and response is the reply 
        with io.BytesIO() as f:#nothing is saved to disk and it closes itself when the block ends
            gTTS(text=request.words, lang='en').write_to_fp(f)#send the requested words to google text to speech and write a mp3 to return
            f.seek(0)#move back to the start of f since writing leves you at end
            song = AudioSegment.from_file(f, format="mp3")#decode the mp3 into audio it can play using pydub
            play(song)#play
        response.response = "OK"
        return response

def main(args=None):
    rclpy.init(args=args)
    speak_service = SpeakService()
    rclpy.spin(speak_service)
    speak_service.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
