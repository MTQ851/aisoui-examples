#!/usr/bin/env bash
# Gemini 原生生图。成功时 candidates[0].content.parts 里有 inlineData.data，finishReason 为 STOP。
set -euo pipefail
curl -sS -X POST \
  "https://api.aisoui.com/v1beta/models/gemini-nano-banana-2.1:generateContent" \
  -H "Authorization: Bearer ${AISOUI_API_KEY}" \
  -H "Content-Type: application/json" \
  --max-time 180 \
  -d '{
    "contents": [{
      "parts": [{"text": "一只在星空下奔跑的柴犬，赛博朋克风格"}]
    }],
    "generationConfig": {
      "responseModalities": ["TEXT", "IMAGE"]
    }
  }'
