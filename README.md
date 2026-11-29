# Aisoui 多语言接入示例

把现有 OpenAI / Gemini 客户端的 **Base URL** 换成 [Aisoui 中转站](https://aisoui.com)，即可调用 Gemini 对话、图片、视频。本仓库只有接入示例，**不含中转站源码**。

[English summary](#english)：Point your OpenAI SDK at `https://api.aisoui.com/v1`.

<p align="center">
  <img src="images/home.png" alt="Aisoui 官网：改一行 Base URL 接入" width="920" />
</p>

- 注册密钥：[aisoui.com](https://aisoui.com)
- OpenAI 兼容：`https://api.aisoui.com/v1`
- Gemini 原生：`https://api.aisoui.com/v1beta`
- 文档：[aisoui.com/docs](https://aisoui.com/docs)

密钥格式 `sk-live-…`，放环境变量 `AISOUI_API_KEY`，不要写进仓库。

<p align="center">
  <img src="images/flow.svg" alt="你的代码 → 官方 SDK → api.aisoui.com → Gemini" width="920" />
</p>

## 30 秒跑通（Python OpenAI SDK）

```powershell
pip install openai
$env:AISOUI_API_KEY="sk-live-你的密钥"
python python/chat.py
```

```python
from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ["AISOUI_API_KEY"],
    base_url="https://api.aisoui.com/v1",
)
print(client.chat.completions.create(
    model="gemini-3.8-flash",
    messages=[{"role": "user", "content": "把这句话原样打回来：Aisoui 中转站"}],
).choices[0].message.content)
```

日常对话用 `gemini-3.8-flash`。更便宜用 `gemini-3.1-flash-lite`。模型 ID 以 [模型列表](https://aisoui.com/models) 为准，不要填 `gpt-4o`。

<p align="center">
  <img src="images/models.png" alt="Aisoui 模型列表" width="920" />
</p>

跑通后可在控制台 [对话游乐场](https://aisoui.com/playground) 对照：

<p align="center">
  <img src="images/playground.png" alt="Aisoui 对话游乐场（当前界面）" width="920" />
</p>

## 提供哪些 SDK / 示例

| 语言 | 用的 SDK | 文件 | 实测 |
|------|----------|------|------|
| Python | 官方 `openai` | [python/chat.py](python/chat.py) | 已跑通 |
| Node.js | 官方 `openai` | [node/chat.mjs](node/chat.mjs) | 已跑通 |
| Java 11+ | `java.net.http` | [java/Chat.java](java/Chat.java) | 已跑通 |
| Go | `go-openai` | [go/chat.go](go/chat.go) | 示例与 Python 同一接口 |
| curl / PowerShell | HTTP | [curl/](curl/) | 与 Java 同一路径 |
| LangChain | `langchain-openai` | [python/langchain_chat.py](python/langchain_chat.py) | 同样改 `base_url` |
| Dify | OpenAI-API-compatible | [dify.md](dify.md) | 填 Base URL 即可 |

完整参数、流式、生图见文档页：

<p align="center">
  <img src="images/docs.png" alt="Aisoui API 文档" width="920" />
</p>

## 各语言怎么跑

Windows PowerShell：

```powershell
$env:AISOUI_API_KEY="sk-live-你的密钥"
```

macOS / Linux：

```bash
export AISOUI_API_KEY="sk-live-你的密钥"
```

本机若开了 HTTP 代理，把 `api.aisoui.com` 加入 `NO_PROXY`（国内直连即可）。

### Python

```bash
pip install -r python/requirements.txt
python python/chat.py
python python/stream.py
python python/image.py          # 超时至少 180 秒，写出 output.png
python python/video.py          # 提交后轮询，成功才计费
python python/langchain_chat.py
```

### Node.js

```bash
cd node
npm install
node chat.mjs
node stream.mjs
```

### Go

```bash
cd go
go run chat.go
```

### Java 11+

```bash
cd java
javac Chat.java && java Chat
```

### curl

```bash
bash curl/list-models.sh
bash curl/chat.sh
bash curl/image.sh              # 生图，会扣费
bash curl/video.sh              # 只提交任务，成功才按秒计费
```

Windows：

```powershell
.\curl\chat.ps1
```

`/v1/models` 只能 **GET**。图片、视频客户端超时建议至少 180 秒。

生图走 Gemini 原生 `v1beta`，也可在 [图片工作室](https://aisoui.com/images) 点着试：

<p align="center">
  <img src="images/image-studio.png" alt="Aisoui 图片工作室（当前界面）" width="920" />
</p>

## 常见错误

| HTTP | 含义 |
|------|------|
| 401 | 密钥没带、带错或已吊销；必须 `Authorization: Bearer`，`x-goog-api-key` 无效 |
| 400 | 参数错误、模型 ID 不对，或余额不足 |
| 402 | 余额不足（视频等） |
| 429 | 过忙，稍后重试 |
| 405 | `/v1/models` 只能 GET |

## 链接

| | |
|--|--|
| 官网 / 控制台 | [https://aisoui.com](https://aisoui.com) |
| API 文档 | [https://aisoui.com/docs](https://aisoui.com/docs) |
| 价格 | [https://aisoui.com/pricing](https://aisoui.com/pricing) |

## English

Aisoui is a hosted, OpenAI-compatible Gemini gateway. Set `base_url` to `https://api.aisoui.com/v1`, use a `sk-live-` key from [aisoui.com](https://aisoui.com), and keep your existing SDK.
