import json
import os

MEMORY_FILE = "memory/chat_memory.json"


# Load memory from file
def load_memory():

    if not os.path.exists(MEMORY_FILE):
        return []

    with open(MEMORY_FILE, "r") as file:
        try:
            data = json.load(file)
        except:
            data = []

    return data


# Save memory to file
def save_memory(user_message, bot_message):

    memory = load_memory()

    conversation = {
        "user": user_message,
        "bot": bot_message
    }

    memory.append(conversation)

    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)


# Get last conversations
def get_last_messages(limit=5):

    memory = load_memory()

    return memory[-limit:]


# Clear memory
def clear_memory():

    with open(MEMORY_FILE, "w") as file:
        json.dump([], file)