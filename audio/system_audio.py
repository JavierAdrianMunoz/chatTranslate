import soundcard as sc
import queue
import threading
import numpy as np


class SystemAudioRecorder:

    SAMPLE_RATE = 16000
    BLOCKSIZE = 1024

    def __init__(self,device_name=None):

        self.running = False

        self.audio_queue = queue.Queue()
        self.device_name = device_name
        self.thread = None

        self.microphone = None

        def find_loopback_device(self):

            devices = sc.all_microphones(
                include_loopback=True
            )

            if self.device_name:

                for device in devices:

                    if self.device_name == str(device):

                        return device

            for device in devices:

                if "Loopback" in str(device):

                    return device

            raise Exception(
                "No se encontró Loopback"
            )

    def start(self):

        if self.running:
            return

        self.running = True

        self.microphone = (
            self.find_loopback_device()
        )

        self.thread = threading.Thread(
            target=self.capture_loop,
            daemon=True
        )

        self.thread.start()

    def stop(self):

        self.running = False

    def capture_loop(self):

        with self.microphone.recorder(
            samplerate=self.SAMPLE_RATE
        ) as recorder:

            while self.running:

                data = recorder.record(
                    numframes=self.BLOCKSIZE
                )

                mono = np.mean(
                    data,
                    axis=1
                )

                self.audio_queue.put(
                    mono.astype(
                        np.float32
                    )
                )

    def get_chunk(self):

        try:

            return self.audio_queue.get_nowait()

        except queue.Empty:

            return None