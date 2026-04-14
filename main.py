import imageio_ffmpeg
import os
import json
import datetime
import time

os.environ["PATH"] += os.pathsep + os.path.dirname(imageio_ffmpeg.get_ffmpeg_exe())

import sounddevice as sd
from scipy.io.wavfile import write
import whisper
import pyttsx3

# ── Settings ──
fs = 16000
duration = 10
AUDIO_PATH = r"C:\Users\nancy\OneDrive\Documents\Sound Recordings\input.wav"
JSON_PATH = r"C:\Users\nancy\PycharmProjects\robocup\output\commands.json"

sd.default.device = 1

# ── TTS Engine ──
engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)

# ── Record ──
print("Recording in 3...")
time.sleep(1)
print("Recording in 2...")
time.sleep(1)
print("Recording in 1...")
time.sleep(1)
print("SPEAK NOW!")

audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
sd.wait()
print("Done. Transcribing...")

# ── Transcribe ──
write(AUDIO_PATH, fs, audio)
model = whisper.load_model("base")
result = model.transcribe(AUDIO_PATH)
transcribed_text = result["text"]
print("You said:", transcribed_text)

# ── Save to JSON ──
entry = {
    "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "text": transcribed_text
}

os.makedirs(os.path.dirname(JSON_PATH), exist_ok=True)  # creates output folder if it doesn't exist

try:
    with open(JSON_PATH, "r") as f:
        data = json.load(f)
except:
    data = []

data.append(entry)
with open(JSON_PATH, "w") as f:
    json.dump(data, f, indent=4)

print("Saved to JSON!")

# ── Speak back ──
engine.say(transcribed_text)
engine.runAndWait()