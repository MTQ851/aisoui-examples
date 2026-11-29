import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.AISOUI_API_KEY,
  baseURL: "https://api.aisoui.com/v1",
});

const stream = await client.chat.completions.create({
  model: "gemini-3.8-flash",
  stream: true,
  messages: [{ role: "user", content: "写一首四句的短诗" }],
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
process.stdout.write("\n");
