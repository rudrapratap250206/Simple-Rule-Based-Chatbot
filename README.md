
# Simple Rule-Based Chatbot

## Project Overview

The Simple Rule-Based Chatbot is a Python-based conversational
application that uses pattern matching and predefined rules
to interact with users.

It identifies user intents such as greetings, help requests,
small talk and goodbye messages. It also contains a small
knowledge base to answer domain-related questions.

## Features

- Pattern matching using Regular Expressions
- Greeting intent detection
- Help intent detection
- Small talk responses
- Goodbye intent detection
- JSON-based knowledge base
- Interactive console interface
- Conversation history logging
- Default response for unknown questions

## Technologies Used

- Python
- Regular Expressions
- JSON
- File Handling
- DateTime
- Git and GitHub

## Project Structure

```text
Simple-Rule-Based-Chatbot/
├── main.py
├── knowledge_base.json
├── data/
│   └── .gitkeep
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or above
- VS Code (recommended)

No external Python libraries are required.

## Installation

1. Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder.

```bash
cd Simple-Rule-Based-Chatbot
```

3. Run the chatbot.

```bash
python main.py
```

## Example Interaction

Bot: Hello! Welcome to my chatbot.

You: Hi

Bot: Hello! How can I help you?

You: What is Python?

Bot: Python is a high-level, interpreted programming language.

You: What is machine learning?

Bot: Machine Learning is a branch of Artificial Intelligence.

You: Bye

Bot: Goodbye! Have a great day.

## Conversation History

The chatbot automatically saves conversations in:

data/conversation_history.jsonl

Each record contains:
- Timestamp
- User message
- Bot response

## Future Enhancements

- Add more intents and responses.
- Expand the knowledge base.
- Implement a graphical user interface.
- Integrate AIML or ChatterBot.
- Add advanced natural language processing.
- Store conversations in a database.

## Author

Rudrapratap Singh