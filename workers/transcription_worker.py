import queue
import threading

from PySide6.QtCore import QObject
from PySide6.QtCore import Signal

from speech.whisper_engine import WhisperEngine


class TranscriptionWorker(QObject):

    transcription_ready = Signal(dict)

    def __init__(self):

        super().__init__()

        self.queue = queue.Queue()

        self.running = True

        self.whisper = WhisperEngine()

        self.thread = threading.Thread(
            target=self.process_loop,
            daemon=True
        )

        self.thread.start()

    def add_audio(self, audio):

        self.queue.put(audio)

    def stop(self):

        self.running = False

    def process_loop(self):

        while self.running:

            try:

                audio = self.queue.get(
                    timeout=1
                )

            except queue.Empty:
                continue

            try:

                result = (
                    self.whisper
                    .transcribe_numpy_audio(audio)
                )

                self.transcription_ready.emit(
                    result
                )

            except Exception as ex:

                print(
                    f"Whisper Error: {ex}"
                )