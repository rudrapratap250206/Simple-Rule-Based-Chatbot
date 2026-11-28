
import re
import json
from datetime import datetime
from pathlib import Path

# ---------------------------------------
# 1. Project paths
# ---------------------------------------

BASE_DIR = Path(__file__).resolve().parent

KNOWLEDGE_FILE = BASE_DIR / "knowledge_base.json"

DATA_DIR = BASE_DIR / "data"

HISTORY_FILE = DATA_DIR / "conversation_history.jsonl"

# ---------------------------------------
# 2. Create data directory
# ---------------------------------------

DATA_DIR.mkdir(exist_ok=True)

# ---------------------------------------
# 3. Load knowledge base
# ---------------------------------------

def load_knowledge_base():

    try:
        with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data.get("knowledge", [])

    except (FileNotFoundError, json.JSONDecodeError):
        print("Warning: Knowledge base could not be loaded.")
        return []

knowledge_base = load_knowledge_base()

# ---------------------------------------
# 4. Define chatbot intents
# ---------------------------------------

intents = {

    "greeting": {
        "patterns": [
            r"\bhello\b",
            r"\bhi\b",
            r"\bhey\b",
            r"\bgood morning\b",
            r"\bgood evening\b"
        ],
        "responses": [
            "Hello! How can I help you?",
            "Hi there! Nice to meet you.",
            "Hey! What would you like to know?"
        ]
    },

    "help": {
        "patterns": [
            r"\bhelp\b",
            r"\bwhat can you do\b",
            r"\bhow can you help\b",
            r"\bcommands\b"
        ],
        "responses": [
            "I can answer basic questions about Python, Java, AI, ML, DBMS, HTML, CSS, algorithms and data structures."
        ]
    },

    "small_talk": {
        "patterns": [
            r"\bhow are you\b",
            r"\bhow are you doing\b",
            r"\bwhat's up\b",
            r"\bthank you\b",
            r"\bthanks\b",
            r"\bnice to meet you\b"
        ],
        "responses": [
            "I'm doing great! Thanks for asking.",
            "I'm fine. How can I assist you?",
            "You're welcome! Happy to help.",
            "Nice to meet you too!"
        ]
    },

    "goodbye": {
        "patterns": [
            r"\bbye\b",
            r"\bgoodbye\b",
            r"\bexit\b",
            r"\bquit\b",
            r"\bsee you\b"
        ],
        "responses": [
            "Goodbye! Have a great day.",
            "See you again!",
            "Thank you for chatting. Bye!"
        ]
    }
}

# ---------------------------------------
# 5. Pattern matching function
# ---------------------------------------

def detect_intent(user_input):

    message = user_input.lower().strip()

    for intent, details in intents.items():

        for pattern in details["patterns"]:

            if re.search(pattern, message):
                return intent

    return None

# ---------------------------------------
# 6. Knowledge base search
# ---------------------------------------

def search_knowledge_base(user_input):

    message = user_input.lower()

    best_answer = None
    best_score = 0

    for item in knowledge_base:

        score = 0

        for keyword in item["keywords"]:

            keyword = keyword.lower()

            pattern = r"\b" + re.escape(keyword) + r"\b"

            if re.search(pattern, message):
                score += len(keyword.split())

        if score > best_score:

            best_score = score
            best_answer = item["answer"]

    return best_answer

# ---------------------------------------
# 7. Generate chatbot response
# ---------------------------------------

def generate_response(user_input):

    intent = detect_intent(user_input)

    # Handle predefined intents

    if intent:

        import random

        return random.choice(intents[intent]["responses"])

    # Search knowledge base

    answer = search_knowledge_base(user_input)

    if answer:
        return answer

    # Default response

    return (
        "Sorry, I don't understand that question. "
        "Type 'help' to see what I can answer."
    )

# ---------------------------------------
# 8. Log conversation history
# ---------------------------------------

def log_conversation(user_input, bot_response):

    conversation = {

        "timestamp": datetime.now().isoformat(timespec="seconds"),

        "user": user_input,

        "bot": bot_response
    }

    with open(HISTORY_FILE, "a", encoding="utf-8") as file:

        file.write(json.dumps(conversation) + "\n")

# ---------------------------------------
# 9. Main chatbot function
# ---------------------------------------

def start_chatbot():

    print("\n===================================")
    print("       SIMPLE RULE-BASED BOT")
    print("===================================")

    print("Bot: Hello! Welcome to my chatbot.")

    print("Bot: Type 'help' to see what I can do.")

    print("Bot: Type 'exit' to end the conversation.")

    print("-----------------------------------")

    while True:

        user_input = input("\nYou: ").strip()

        if not user_input:

            print("Bot: Please enter something.")
            continue

        response = generate_response(user_input)

        print("Bot:", response)

        # Save conversation

        log_conversation(user_input, response)

        # Stop chatbot after goodbye

        if detect_intent(user_input) == "goodbye":

            break

    print("\nConversation ended successfully.")

    print("Conversation history saved in data folder.")

# ---------------------------------------
# 10. Execute program
# ---------------------------------------

if __name__ == "__main__":

    start_chatbot()