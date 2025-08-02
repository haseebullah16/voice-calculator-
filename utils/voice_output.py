# utils/voice_output.py

import pyttsx3

engine = pyttsx3.init()

def speak(text):
    print(f"Speaking: {text}")
    engine.say(text)
    engine.runAndWait()
# utils/voice_input.py

import speech_recognition as sr

def listen_to_user():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Listening...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print(f"🗣️ You said: {command}")
        return command
    except sr.UnknownValueError:
        print("😕 Sorry, I couldn't understand.")
        return None
    except sr.RequestError:
        print("⚠️ Speech service error.")
        return None
# utils/voice_output.py

import pyttsx3

engine = pyttsx3.init()

def speak(text):
    print(f"Speaking: {text}")
    engine.say(text)
    engine.runAndWait()
