from chata.bot import chatbot

def start_chat():
    print("Welcome to TerminalBot! Type 'exit' to quit.")
    while True:
        user_input = input("user: ")
        if user_input.lower() == 'exit':
            print("bot: Goodbye! Have a great day!")
            break
        response = chatbot.get_response(user_input)
        print(f"bot: {response}")

if __name__ == "__main__":
    start_chat()
