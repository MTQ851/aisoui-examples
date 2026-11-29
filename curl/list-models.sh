#!/usr/bin/env bash
# 列出对话模型。密钥放环境变量，不要写进命令历史以外的文件。
set -euo pipefail
curl -sS "https://api.aisoui.com/v1/models" \
  -H "Authorization: Bearer ${AISOUI_API_KEY}"
