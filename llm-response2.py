#cli chatbot    
import ollama

def response(user):

    stream = ollama.chat(

        model="gemma3:latest",

        messages=[
            {
                "role": "system",
                "content": "You are a friendly AI assistant. Explain concepts simply."
            },
            {
                "role": "user",
                "content": user
            }
        ],

        stream=True
    )

    print("\nBot: ", end="")

    for chunk in stream:
        print(
            chunk["message"]["content"],
            end="",
            flush=True
        )
    print("\n")


print("===================================")
print("      Welcome to My AI Chatbot")
print("===================================")

while True:

    user = input("\nYou: ")

    if user.lower() == "bye":
        print("\nBot: Goodbye! Have a nice day!")
        break

    response(user)