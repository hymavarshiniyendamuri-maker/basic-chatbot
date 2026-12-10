
def chatbot():

    print("================================")
    print("       WELCOME TO CHATBOT")
    print("================================")

    print("Hello! I am Python Chatbot.")
    print("You can talk to me.")
    print("Type 'bye' to exit.")

    while True:

        user = input("\nYou: ").lower().strip()

        if user == "hello" or user == "hi":
            print("Bot: Hi! How can I help you?")

        elif user == "how are you":
            print("Bot: I'm fine, thanks! How are you?")

        elif user == "what is your name":
            print("Bot: My name is Python Chatbot.")

        elif user == "who created you":
            print("Bot: I was created using Python programming.")

        elif user == "what can you do":
            print("Bot: I can answer simple predefined questions.")

        elif user == "good morning":
            print("Bot: Good morning! Have a nice day.")

        elif user == "thank you":
            print("Bot: You're welcome!")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

    print("\nChat ended. Thank you!")


# Start chatbot
chatbot()
