import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from speech.whisper_engine import WhisperEngine


def main():
    engine = WhisperEngine()
    
    # Ruta correcta dentro de tests/audio/
    audio_file = os.path.join(os.path.dirname(__file__), "audio", "sample.mp3")
    result = engine.transcribe_file(audio_file)
    
    print(result)


if __name__ == "__main__":
    main()