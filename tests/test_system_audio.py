import soundcard as sc
import numpy as np

mic = sc.get_microphone(
    "CORSAIR",
    include_loopback=True
)

print("Usando:", mic)

with mic.recorder(
    samplerate=16000
) as recorder:

    data = recorder.record(
        numframes=16000 * 5
    )

print("Shape:", data.shape)
print("Max:", np.max(np.abs(data)))