import requests

print("Type 'quit' to exit")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = requests.post("http://127.0.0.1:8000/get_response/", json={"message": user_input})
    print("Bot:", response.json()["response"])
