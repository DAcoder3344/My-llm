import ollama

system_prompt = {'role': 'system', 'content': 'You are a helpful and concise assistant.'}
history = []

print("Chat started! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ['quit', 'exit']:
        break

    history.append({'role': 'user', 'content': user_input})
    messages = [system_prompt] + history[-6:]

    print("\nAI: ", end="", flush=True)
    full_reply = ""
    
    for chunk in ollama.chat(model='qwen2.5:1.5b', messages=messages, stream=True):
        word = chunk['message']['content']
        print(word, end="", flush=True)
        full_reply += word

    print("\n")
    history.append({'role': 'assistant', 'content': full_reply})
