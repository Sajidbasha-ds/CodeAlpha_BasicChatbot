


import random

# Exit keywords that end the conversation
EXIT_WORDS = ["bye", "goodbye", "exit", "quit"]


def get_response(user_input):
    """
    Take the user's message (already lowercased/stripped) and
    return an appropriate rule-based response.
    """
    text = user_input.lower().strip()

    if text in EXIT_WORDS:
        return "Goodbye! Have a great day!"

    elif text in ["hello", "hi", "hey"]:
        return random.choice(["Hi!", "Hello there!", "Hey! How can I help you?"])

    elif "how are you" in text:
        return "I'm fine, thanks! How about you?"

    elif "your name" in text:
        return "I'm a simple chatbot built for the CodeAlpha Python internship!"

    elif "what can you do" in text or "help" in text:
        return "I can chat about basic greetings! Try saying hello, asking how I am, or saying bye."

    elif "thank" in text:
        return "You're welcome!"

    elif text == "":
        return "Please type something so I can respond."

    else:
        return "Sorry, I didn't understand that. Could you rephrase?"


def chat():
    print("=" * 45)
    print("Simple Chatbot (type 'bye' to exit)")
    print("=" * 45)
    print("Bot: Hi! I'm a simple chatbot. Say hello to get started.")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Bot:", response)

        if user_input.lower().strip() in EXIT_WORDS:
            break


if __name__ == "__main__":
    chat()
