# Windows PowerShell
# $env:AISOUI_API_KEY = "sk-live-你的密钥"
Invoke-RestMethod `
  -Uri "https://api.aisoui.com/v1/chat/completions" `
  -Method Post `
  -Headers @{ Authorization = "Bearer $env:AISOUI_API_KEY" } `
  -ContentType "application/json" `
  -Body '{"model":"gemini-3.8-flash","messages":[{"role":"user","content":"把这句话原样打回来：Aisoui 中转站"}]}'
