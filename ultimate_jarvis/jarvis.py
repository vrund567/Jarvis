from listen import listen
from voice import speak
from automation import run_task
from brain import ask_ai
from memory.memory import save_memory

speak("Hello. I am Jarvis. Your AI assistant.")

while True:

    command = listen()

    if command == "":
        continue

    if "exit" in command:
        speak("Goodbye")
        break

    task = run_task(command)

    if task:
        speak(task)

    else:
        answer = ask_ai(command)

        save_memory(command, answer)

        speak(answer)