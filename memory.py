import json
import os

FILE_NAME = "conversation.json"

def clear_memory():

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump([], file)
        
def load_memory():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return json.load(file)


def save_memory(user_message, bot_message):
    history = load_memory()

    history.append({
        "user": user_message,
        "bot": bot_message
    })

    # Sirf last 10 conversations rakho
    history = history[-10:]

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)