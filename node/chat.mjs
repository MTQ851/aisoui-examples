import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.AISOUI_API_KEY,
  baseURL: "https://api.aisoui.com/v1",
});

const completion = await client.chat.completions.create({
  model: "gemini-3.8-flash",
  messages: [{ role: "user", content: "把这句话原样打回来：Aisoui 中转站" }],
});
console.log(completion.choices[0]?.message?.content);
