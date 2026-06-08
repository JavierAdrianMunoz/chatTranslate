import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from audio.microphone import MicrophoneRecorder
import time


def main():

    recorder = MicrophoneRecorder()

    recorder.start()

    print(
        "Habla durante 10 segundos..."
    )

    time.sleep(10)

    audio = recorder.get_audio_buffer()

    recorder.stop()

    if audio is not None:

        print(
            f"Muestras capturadas: {len(audio)}"
        )

    else:

        print(
            "No se capturó audio"
        )


if __name__ == "__main__":
    main()