import numpy as np
import threading
import time

from PySide6.QtCore import QObject, Signal

from audio.microphone import MicrophoneRecorder
from audio.vad import VoiceActivityDetector

from workers.transcription_worker import TranscriptionWorker
from workers.translation_worker import TranslationWorker


class MicWorker(QObject):

    original_text_signal = Signal(str)
    translated_text_signal = Signal(str)
    history_signal = Signal(str)
    status_signal = Signal(str)

    def __init__(self, target_language="es",device_name=None):

        super().__init__()

        self.target_language = target_language

        self.running = False

        self.mic = MicrophoneRecorder(
            device_name=device_name
        )

        self.vad = VoiceActivityDetector(
            silence_threshold=0.01,
            silence_duration=1.0
        )

        self.speech_buffer = []

        # Workers especializados
        self.transcription_worker = TranscriptionWorker()

        self.translation_worker = TranslationWorker()

        # Conexión de señales
        self.transcription_worker.transcription_ready.connect(
            self.on_transcription_ready
        )

        self.translation_worker.translation_ready.connect(
            self.on_translation_ready
        )

    def start(self):

        if self.running:
            return

        self.running = True

        self.mic.start()

        self.thread = threading.Thread(
            target=self.process_loop,
            daemon=True
        )

        self.thread.start()

        self.status_signal.emit(
            "Micrófono activo"
        )

    def stop(self):

        self.running = False

        self.mic.stop()

        self.transcription_worker.stop()

        self.translation_worker.stop()

        self.status_signal.emit(
            "Micrófono detenido"
        )

    def process_loop(self):

        while self.running:

            chunk = self.mic.get_chunk()

            if chunk is None:

                time.sleep(0.05)
                continue

            self.speech_buffer.append(chunk)

            speech_finished = self.vad.process_chunk(
                chunk
            )

            if speech_finished:

                self.process_speech()

    def process_speech(self):

        if not self.speech_buffer:
            return

        try:

            audio = np.concatenate(
                self.speech_buffer
            )

            self.speech_buffer.clear()

            self.transcription_worker.add_audio(
                audio
            )

        except Exception as ex:

            self.status_signal.emit(
                f"Error procesando audio: {ex}"
            )

    def on_transcription_ready(self, result):

        try:

            text = result.get(
                "text",
                ""
            ).strip()

            if not text:
                return

            source_language = result.get(
                "language",
                "unknown"
            )

            self.translation_worker.add_text(
                text=text,
                source_language=source_language,
                target_language=self.target_language
            )

        except Exception as ex:

            self.status_signal.emit(
                f"Error transcripción: {ex}"
            )

    def on_translation_ready(
        self,
        original,
        translated,
        source_language
    ):

        try:

            self.original_text_signal.emit(
                original
            )

            self.translated_text_signal.emit(
                translated
            )

            history_text = (
                f"[{source_language}] "
                f"{original} -> {translated}"
            )

            self.history_signal.emit(
                history_text
            )

        except Exception as ex:

            self.status_signal.emit(
                f"Error traducción: {ex}"
            )