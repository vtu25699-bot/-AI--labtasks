# Simple Chatbot System in Python

def chatbot_response(user_input):
    """Return chatbot's response based on keyword matching."""
    user_input = user_input.lower()

    # Greetings
    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return "Hello! 👋 I'm your ChatBot. How can I help you today?"

    # About chatbot
    elif "who are you" in user_input or "what are you" in user_input:
        return "I'm a simple rule-based chatbot made in Python!"

    # Asking about weather
    elif "weather" in user_input:
        return "I can’t check live weather 🌦️, but it’s always sunny in my code!"

    # Asking about name
    elif "your name" in user_input:
        return "You can call me PyBot 🤖!"

    # Asking about creator
    elif "who created you" in user_input or "developer" in user_input:
        return "I was created by a Python programmer who loves AI and logic."

    # Goodbye messages
    elif any(word in user_input for word in ["bye", "goodbye", "see you"]):
        return "Goodbye! 👋 Have a great day!"

    # Default fallback
    else:
        return "Hmm... I didn’t understand that. Could you rephrase it?"


def chat():
    """Main chat loop."""
    print("🤖 PyBot: Hi there! I'm your friendly chatbot.")
    print("Type 'bye' to end the chat.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["bye", "exit", "quit"]:
            print("🤖 PyBot: Goodbye! 👋")
            break
        response = chatbot_response(user_input)
        print(f"🤖 PyBot: {response}\n")


# ---- Run the chatbot ----
if __name__ == "__main__":
    chat()
