import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from audio.vad import VoiceActivityDetector
from audio.microphone import MicrophoneRecorder

import time


def main():

    mic = MicrophoneRecorder()

    vad = VoiceActivityDetector()

    mic.start()

    print(
        "Habla y luego guarda silencio..."
    )

    while True:

        audio = mic.get_audio_buffer()

        if audio is None:
            time.sleep(0.1)
            continue

        end_of_speech = vad.process_chunk(
            audio
        )

        if end_of_speech:

            print(
                "Fin de frase detectado"
            )


if __name__ == "__main__":
    main()