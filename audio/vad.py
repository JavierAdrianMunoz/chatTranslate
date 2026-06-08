import numpy as np
import time


class VoiceActivityDetector:

    def __init__(
        self,
        silence_threshold=0.01,
        silence_duration=1.0
    ):

        self.silence_threshold = silence_threshold
        self.silence_duration = silence_duration

        self.last_voice_time = time.time()
        self.speaking = False

    def process_chunk(self, audio_chunk):

        rms = np.sqrt(
            np.mean(
                np.square(audio_chunk)
            )
        )

        print(f"RMS={rms:.5f}")
        current_time = time.time()

        if rms > self.silence_threshold:

            self.last_voice_time = current_time
            self.speaking = True

            return False

        if self.speaking:

            elapsed = current_time - self.last_voice_time

            if elapsed >= self.silence_duration:

                self.speaking = False

                return True

        return False