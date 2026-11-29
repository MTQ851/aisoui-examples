# Dify 接入 Aisoui

用 **OpenAI-API-compatible** 供应商，不要用官方 OpenAI 供应商（那一项会固定走 `api.openai.com`）。

接口字段、模型 ID 与官网文档一致：

<p align="center">
  <img src="images/docs.png" alt="Aisoui API 文档，Dify 的 Base URL 填同一地址" width="920" />
</p>

## 对话

1. 打开 [aisoui.com](https://aisoui.com) 注册，控制台创建 API Key（`sk-live-` 开头）。
2. Dify：设置 → 模型供应商 → 添加 **OpenAI-API-compatible**。
3. 填写：
   - **API Base URL**：`https://api.aisoui.com/v1`（末尾不要加 `/chat/completions`，也不要写成 `/v1/v1`）
   - **API Key**：控制台里的密钥
   - **模型名称**：填模型 ID，例如 `gemini-3.8-flash`（不要填显示名，也不要填 `gpt-4o`）
   - **模型类型**：对话
4. 保存后先在「系统模型设置」里测一次连通性，再去编排应用。

## 图片 / 音乐 / 视频

Dify 的 OpenAI 兼容供应商主要覆盖对话。图片、音乐、视频不在这项兼容范围内。

工作流里用 **HTTP 请求** 节点直接打 Aisoui：

- 图片：`POST https://api.aisoui.com/v1beta/models/gemini-nano-banana-2.1:generateContent`
- 视频：`POST https://api.aisoui.com/v1/videos/generations`，再用 GET 轮询任务 id
- Header：`Authorization: Bearer sk-live-你的密钥`

完整参数见 [aisoui.com/docs](https://aisoui.com/docs)。

## 排查

| 现象 | 先看这里 |
|------|----------|
| 保存时就报连接失败 | Base URL 是否多了 `/v1/v1`，或少了 `/v1` |
| 能连上但报模型不存在 | 模型名是否填成了显示名，应填 `gemini-3.8-flash` |
| 对话正常、工具调用异常 | 先用纯对话验证链路 |
| 长文超时 | 框架侧超时；流式开了但前端没消费 |
