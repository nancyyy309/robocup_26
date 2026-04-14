import whisper

model = whisper.load_model("base")  # tiny / base / small / medium / large

result = model.transcribe(r"C:\Users\nancy\OneDrive\Documents\Sound Recordings\input.wav")
print("Transcription:", result["text"])