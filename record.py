import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np

fs = 16000      # 16kHz — best for speech recognition
duration = 5    # seconds, change as needed

# Uncomment to see all devices and find your mic index:
# print(sd.query_devices())
# sd.default.device = 1  # ← set your mic number here if needed

print("Recording... Speak now!")
audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
sd.wait()
print("Done recording.")

write(r"input\input.wav", fs, audio)
print("Saved to input/input.wav")