import sounddevice as sd
import numpy as np
import threading
import queue


class MicrophoneRecorder:

    SAMPLE_RATE = 16000
    CHANNELS = 1
    BLOCKSIZE = 1024

    def __init__(self, device_name):
        self.device_name = device_name
        self.stream = None
        self.running = False

        self.audio_queue = queue.Queue()

    def callback(
        self,
        indata,
        frames,
        time_info,
        status
    ):

        if status:
            print(status)

        self.audio_queue.put(
            indata.copy()
        )

    def start(self):

        if self.running:
            return

        self.running = True

        self.stream = sd.InputStream(
            device=self.device_name,
            samplerate=self.SAMPLE_RATE,
            channels=self.CHANNELS,
            blocksize=self.BLOCKSIZE,
            callback=self.callback,
            dtype="float32"
        )

        self.stream.start()

    def stop(self):

        self.running = False

        if self.stream:

            self.stream.stop()
            self.stream.close()

            self.stream = None

    def get_chunk(self):

        try:

            chunk = self.audio_queue.get_nowait()

            return chunk.flatten()

        except queue.Empty:

            return None