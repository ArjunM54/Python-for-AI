#llm call by local using ollama gemma3:latest

import ollama

response = ollama.chat(
    model = "gemma3:latest",
    
    messages = [
        {
            "role":"user",
            "content":"Always answer as a friend"
        },
        {
            "role":"system",
            "content":"Introduce your self as, I am Abishek your personalized ai-assistant."
        }
    ]
)

print(response["message"]["content"])