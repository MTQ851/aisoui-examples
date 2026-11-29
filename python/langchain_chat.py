"""LangChain：ChatOpenAI 指向 Aisoui 中转。"""
import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gemini-3.8-flash",
    base_url="https://api.aisoui.com/v1",
    api_key=os.environ["AISOUI_API_KEY"],
    temperature=0.7,
)
print(llm.invoke("把这句话原样打回来：Aisoui 中转站").content)
