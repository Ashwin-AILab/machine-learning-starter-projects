print("AI Study Assistant")

while True:
    question = input("You: ").lower()

    if "python" in question:
        print("Bot: Python is a popular programming language.")

    elif any(word in question for word in ["hi", "hlo", "hey", "hello"]):
        print("Bot: Hello, dear user!")
        print("Bot: Tell me what's on your mind today.")

    elif "ai" in question:
        print("Bot: AI enables machines to learn and make decisions.")

    elif "bye" in question:
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: I don't know that yet.")