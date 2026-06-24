import pyttsx3


SPEECH_MAP = {
    "Good rep": "Good rep",
    "Go lower": "Go lower",
    "Straighten your back": "Straighten your back",
    "Keep head neutral": "Keep your head straight",
    "Fix hip position": "Fix your hip position",
    "Keep elbows tucked": "Keep elbows tucked",
    "Tracking Started": "Tracking started",
    "Tracking Stopped": "Tracking stopped",
    "Raise right hand to start": "Raise right hand to start"
}


def speak(text):
    spoken = SPEECH_MAP.get(text, text)

    engine = pyttsx3.init()
    engine.setProperty("rate", 165)
    engine.setProperty("volume", 1.0)

    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[1].id)

    engine.say(spoken)
    engine.runAndWait()

    del engine
