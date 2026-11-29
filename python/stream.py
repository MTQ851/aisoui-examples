"""流式对话：stream=True，按块打印。"""
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AISOUI_API_KEY"],
    base_url="https://api.aisoui.com/v1",
)

stream = client.chat.completions.create(
    model="gemini-3.8-flash",
    stream=True,
    messages=[{"role": "user", "content": "写一首四句的短诗"}],
)
for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
print()
