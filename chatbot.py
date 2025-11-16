import cohere

def chat():
    co = cohere.ClientV2("<<apiKey>>")

    print("Cohere Chatbot is running. Type 'exit' to quit.\n")

    messages = []  # store conversation history

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        # Add user message to history
        messages.append({"role": "user", "content": user_input})

        response = co.chat(
            model="command-a-03-2025",
            messages=messages
        )

        reply = response.message.content[0].text
        print("Bot:", reply)

        # Add bot message to history so it keeps memory
        messages.append({"role": "assistant", "content": reply})

if __name__ == "__main__":
    chat()
