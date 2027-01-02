from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

history = [
    {"role":"system","content":"You are a python language teacher"}
]

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    history.append({
        "role":"user",
        "content":user_input
    })


    try:
        chat_completion = client.chat.completions.create(
                    messages=history,
                    model="openai/gpt-oss-20b",
            )
    except Exception as e:
        print("Error:",e)
        history.pop()
        continue

    reply = chat_completion.choices[0].message.content

    print("AI:",reply)

    history.append({
        "role":"assistant",
        "content":reply
    })

    print("--History--")
    for message in history:
        print(message["role"], ":", message["content"])
        print("-------")