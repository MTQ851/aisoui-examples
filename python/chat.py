"""对话：OpenAI SDK，只改 base_url 和 model。"""
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AISOUI_API_KEY"],
    base_url="https://api.aisoui.com/v1",
)

completion = client.chat.completions.create(
    model="gemini-3.8-flash",
    messages=[{"role": "user", "content": "把这句话原样打回来：Aisoui 中转站"}],
)
print(completion.choices[0].message.content)
