#!/usr/bin/env bash
# 视频是异步：本脚本只提交任务。把返回的 id 填进下面的 GET 再轮询，
# status=succeeded 时取 video.url。失败不计费。
set -euo pipefail
curl -sS -X POST "https://api.aisoui.com/v1/videos/generations" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${AISOUI_API_KEY}" \
  -d '{
    "model": "minimax-h3-highspeed",
    "prompt": "无人机航拍日落时的海岸线，电影感",
    "duration_seconds": 6,
    "aspect_ratio": "16:9"
  }'
echo
echo "记下 id 后轮询："
echo "curl -sS \"https://api.aisoui.com/v1/videos/generations/任务id\" -H \"Authorization: Bearer \$AISOUI_API_KEY\""
