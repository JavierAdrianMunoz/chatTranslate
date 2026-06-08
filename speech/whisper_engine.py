import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from faster_whisper import WhisperModel

import tempfile
import os


class WhisperEngine:

    def __init__(
        self,
        model_size="small",
        device="cpu",
        compute_type="int8"
    ):

        print("Cargando modelo Whisper...")

        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type
        )

    print("Whisper cargado correctamente")

    def transcribe_file(self, audio_file_path):

        segments, info = self.model.transcribe(
            audio_file_path,
            beam_size=5,
            vad_filter=True
        )

        text_parts = []

        for segment in segments:
            text_parts.append(segment.text)

        text = " ".join(text_parts).strip()

        return {
            "text": text,
            "language": info.language,
            "language_probability": info.language_probability
        }

    def transcribe_numpy_audio(self, audio_array, sample_rate=16000):

        import soundfile as sf

        temp_file = tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        )

        temp_path = temp_file.name

        temp_file.close()

        try:
            audio_array = audio_array.astype("float32")
            sf.write(
                temp_path,
                audio_array,
                sample_rate
            )

            result = self.transcribe_file(temp_path)

            return result

        finally:

            if os.path.exists(temp_path):
                os.remove(temp_path)