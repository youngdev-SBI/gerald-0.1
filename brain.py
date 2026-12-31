from datetime import datetime
import os

def gerald_brain(command):
    command = command.lower().strip()

    if "hello" in command or command == "hi":
        return "Hello! Gerald is online."

    elif "time" in command:
        return "The time is " + datetime.now().strftime("%H:%M")

    elif "date" in command:
        return "its " + datetime.now().strftime("%d %B %Y")

    elif "who are you" in command:
        return "I am your devolpin indie ai."

    elif "open notepad" in command:
        os.startfile("notepad.exe")
        return "Opening Notepad."

    elif "goodbye" in command:
        return "Goodbye!"

    elif "67" in command:
        return "67 was a viral meme born in 2025 and lived to 2026"

    else:
        return "sorry i didnt under stand you."
   
while True:
    user_command = input("user: ")

    if user_command.lower() == "exit":
        print("GERALD: Goodbye!")
        break

    response = gerald_brain(user_command)
    print("GERALD:", response)