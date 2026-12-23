import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("SILICONFLOW_API_KEY"),
    base_url="https://api.siliconflow.cn/v1",
)

response = client.chat.completions.create(
    model="THUDM/GLM-4-9B-0414",
    messages=[
        {"role": "system", "content": "你是一个信息抽取助手。只输出 JSON，不要输出任何解释。"},
        {"role": "user", "content": "从这句话里抽取城市和天气，字段名叫 city 和 weather：今天武汉晴，气温25度。"},
    ],
    response_format={"type": "json_object"},
)

text = response.choices[0].message.content
print("模型原样返回：", text)

data = json.loads(text)  # 把 JSON 文字变成 Python 字典
print("城市：", data["city"])
print("天气：", data["weather"])
