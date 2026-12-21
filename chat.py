import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # 把 .env 里的密钥读进环境变量

client = OpenAI(
    api_key=os.getenv("SILICONFLOW_API_KEY"),
    base_url="https://api.siliconflow.cn/v1",
)

response = client.chat.completions.create(
    model="THUDM/GLM-4-9B-0414",
    messages=[
        {"role": "user", "content": "用三句话解释什么是API"},
    ],
)

print(response.choices[0].message.content)
