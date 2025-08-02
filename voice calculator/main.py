# main.py

import sys
import os
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from utils.voice_input import listen_to_user
from utils.voice_output import speak
from utils.parser import parse_math_command
from core.calculator import evaluate_expression

def main():
    speak("Welcome! I am your voice calculator. Speak your math problem.")
    command = listen_to_user()
    if command:
        expression = parse_math_command(command)
        result = evaluate_expression(expression)
        speak(f"The answer is {result}")

if __name__ == "__main__":
    main()

