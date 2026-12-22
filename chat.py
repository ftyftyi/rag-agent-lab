import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("SILICONFLOW_API_KEY"),
    base_url="https://api.siliconflow.cn/v1",
)

messages = []  # 对话历史：每轮往里加一句

print("开始聊天吧（输入 exit 退出）")

while True:
    question = input("你：")
    if question == "exit":
        break

    messages.append({"role": "user", "content": question})

    stream = client.chat.completions.create(
        model="THUDM/GLM-4-9B-0414",
        messages=messages,
        stream=True,
    )

    print("AI：", end="")
    reply = ""
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            piece = chunk.choices[0].delta.content
            reply += piece
            print(piece, end="", flush=True)
    print()

    messages.append({"role": "assistant", "content": reply})
