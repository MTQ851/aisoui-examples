"""文生图：Gemini 原生 generateContent，图片在 inlineData.data。"""
import base64
import os

import httpx

API_KEY = os.environ["AISOUI_API_KEY"]
URL = "https://api.aisoui.com/v1beta/models/gemini-nano-banana-2.1:generateContent"

payload = {
    "contents": [{"parts": [{"text": "一只在星空下奔跑的柴犬，赛博朋克风格"}]}],
    "generationConfig": {"responseModalities": ["TEXT", "IMAGE"]},
}

resp = httpx.post(
    URL,
    headers={"Authorization": f"Bearer {API_KEY}"},
    json=payload,
    timeout=180.0,
)
resp.raise_for_status()

for part in resp.json()["candidates"][0]["content"]["parts"]:
    inline = part.get("inlineData")
    if inline and inline.get("data"):
        with open("output.png", "wb") as f:
            f.write(base64.b64decode(inline["data"]))
        print("saved output.png")
    elif part.get("text"):
        print(part["text"])
