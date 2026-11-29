#!/usr/bin/env bash
set -euo pipefail
curl -sS "https://api.aisoui.com/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${AISOUI_API_KEY}" \
  -d '{
    "model": "gemini-3.8-flash",
    "messages": [
      {"role": "user", "content": "把这句话原样打回来：Aisoui 中转站"}
    ]
  }'
