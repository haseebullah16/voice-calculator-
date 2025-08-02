# utils/parser.py

import re

def parse_math_command(command):
    # Convert words to math symbols
    command = command.lower()
    command = command.replace("plus", "+")
    command = command.replace("minus", "-")
    command = command.replace("times", "*")
    command = command.replace("multiplied by", "*")
    command = command.replace("divide", "/")
    command = command.replace("divided by", "/")

    # Optional: remove extra words
    command = re.sub(r"what is|calculate|equals|equal to", "", command)
    command = command.strip()

    return command
