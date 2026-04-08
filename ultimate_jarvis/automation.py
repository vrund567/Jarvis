import webbrowser
import os
import pyautogui

def run_task(command):

    if "open youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    if "open google" in command:
        webbrowser.open("https://google.com")
        return "Opening Google"

    if "open notepad" in command:
        os.system("notepad")
        return "Opening Notepad"

    if "screenshot" in command:
        img = pyautogui.screenshot()
        img.save("screenshot.png")
        return "Screenshot taken"

    return None