def chatbot_response(user_input):
    text = user_input.lower().strip()

    if text in ["hello", "hi", "hey"]:
        return "Hi! How can I help you today?"
    elif text in ["how are you", "how are you?"]:
        return "I'm doing great! Thanks for asking. How about you?"
    elif text in ["what is your name", "what is your name?", "who are you"]:
        return "I am a simple Python chatbot."
    elif text in ["help", "what can you do"]:
        return "You can greet me, ask how I am, or type 'bye' to exit."
    elif text in ["bye", "goodbye", "exit"]:
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I didn't understand that. Try typing 'hello', 'how are you', or 'bye'."

def start_chat():
    print("Chatbot started! Type 'bye' to quit.\n")
    while True:
        user_message = input("You: ")
        reply = chatbot_response(user_message)
        print("Bot:", reply)

        if user_message.lower().strip() in ["bye", "goodbye", "exit"]:
            break

if __name__ == "__main__":
    start_chat()