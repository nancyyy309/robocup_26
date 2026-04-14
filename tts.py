import pyttsx3

engine = pyttsx3.init()


engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)

text = "Hello! My name is Nancy."
engine.say(text)
engine.runAndWait()
