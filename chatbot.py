print("🤖 Abbas AI Chatbot")

while True:
    user = input("You: ").lower()

    if "hello" in user:
        print("Bot: Hello! Nice to meet you 😊")

    elif "name" in user:
        print("Bot: I am Abbas AI assistant.")

    elif "ai" in user or "artificial intelligence" in user:
        print("Bot: AI is technology that makes machines think like humans.")

    elif "how are you" in user:
        print("Bot: I am doing great! Thanks for asking.")

    elif "study" in user:
        print("Bot: Studying AI is a great choice for your future!")

    elif "china" in user:
        print("Bot: China has many top universities for technology.")

    elif "university" in user:
        print("Bot: I recommend Zhejiang University for AI studies.")

    elif "bye" in user:
        print("Bot: Goodbye Abbas! 🚀")
        break

    else:
        print("Bot: Sorry, I am still learning. Try something else.")
