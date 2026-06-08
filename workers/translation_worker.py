import queue
import threading

from PySide6.QtCore import QObject
from PySide6.QtCore import Signal

from translation.translator import Translator


class TranslationWorker(QObject):

    translation_ready = Signal(
        str,
        str,
        str
    )

    def __init__(self):

        super().__init__()

        self.queue = queue.Queue()

        self.running = True

        self.translator = Translator()

        self.thread = threading.Thread(
            target=self.process_loop,
            daemon=True
        )

        self.thread.start()

    def add_text(
        self,
        text,
        source_language,
        target_language
    ):

        self.queue.put(
            (
                text,
                source_language,
                target_language
            )
        )

    def stop(self):

        self.running = False

    def process_loop(self):

        while self.running:

            try:

                (
                    text,
                    source_language,
                    target_language
                ) = self.queue.get(
                    timeout=1
                )

            except queue.Empty:
                continue

            try:

                translated = (
                    self.translator.translate(
                        text,
                        target_language
                    )
                )

                self.translation_ready.emit(
                    text,
                    translated,
                    source_language
                )

            except Exception as ex:

                print(
                    f"Translation Error: {ex}"
                )

            self.translation_ready.emit(
                text,
                translated,
                source_language
            )