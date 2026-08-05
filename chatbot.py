# Task 5: Mini AI Project - Rule-Based Chatbot
# A simple chatbot that responds using if-elif statements (no ML)

def chatbot_response(user_input):
    """Takes user input and returns a bot response based on simple rules."""
    text = user_input.lower().strip()

    if text in ["hello", "hi", "hey"]:
        return "Hello! Welcome."

    elif text in ["how are you", "how are you?"]:
        return "I'm fine."

    elif text in ["what is your name", "what is your name?"]:
        return "I am a simple rule-based chatbot."

    elif text in ["what can you do", "what can you do?"]:
        return "I can chat with you using some basic pre-set rules!"

    elif "your name" in text:
        return "I am a simple rule-based chatbot."

    elif "time" in text:
        return "Sorry, I can't check the time right now."

    elif "help" in text:
        return "Sure, I'm here to help! Ask me something simple."

    elif "thank" in text:
        return "You're welcome!"

    elif text in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye!"

    else:
        return "Sorry, I didn't understand that. Can you rephrase?"


def main():
    print("=== Simple Rule-Based Chatbot ===")
    print("(Type 'bye' to exit)\n")

    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print("Bot:", response)

        if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            break


if __name__ == "__main__":
    main()
