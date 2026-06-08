# Traductor en Tiempo Real

## Objetivo

Capturar audio desde:

1. Micrófono
2. Audio del sistema

Detectar idioma automáticamente.

Traducir al idioma seleccionado.

Mostrar resultados en tiempo real.

---

## Flujo General

Audio
↓
VAD
↓
Speech To Text
↓
Detección Idioma
↓
Traducción
↓
UI

---

## Módulos

audio/
    microphone.py
    system_audio.py
    vad.py

speech/
    whisper_engine.py

translation/
    translator.py

workers/
    mic_worker.py
    system_worker.py

ui/
    main_window.py

---

## Tecnologías

UI:
- PySide6

Speech To Text:
- Faster Whisper

Voice Activity Detection:
- Silero VAD

Traducción:
- Google Translate

Audio:
- SoundDevice
- SoundCard

---

## Objetivos futuros

- TTS
- Overlay flotante
- Historial persistente
- Exportación
- Traducción bidireccional