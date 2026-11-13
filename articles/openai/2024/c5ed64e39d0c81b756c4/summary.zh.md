---
article_id: c5ed64e39d0c81b756c4
source_content_hash: 90dc2e3b3d572b5adb7b01c25530a1a96f5e8a96d73e4576268f05ef5c8c87db
generated_at: '2026-11-13T07:36:05+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: fa6577cae62386
source_anchor: The Realtime API improves this by streaming audio inputs and outputs
  directly, enabling more natural conversational experiences.
validation: schema, Chinese text, exact source anchor, source version
---

# Realtime API：构建低延迟语音交互

文章介绍 Realtime API 的公开测试版，通过与 GPT‑4o 的持续 WebSocket 连接流式交换音频，支持语音对话、自动处理中断和函数调用，减少转录、文本推理与语音合成的串联环节。文章同时介绍面向较低实时性需求的 Chat Completions 音频接口；后续补注记录了新增语音、缓存计价、取消同时会话数量限制，以及2025年8月正式可用。

**阅读价值：**帮助开发者比较实时语音流与普通音频请求的架构取舍，并了解如何把对话接入业务动作及客户信息。

**证据与限制：**初始模型、价格和限制属于历史发布条件，部分已被补注更新；合作应用未提供教育或健康效果验证，安全测试结论也不等于消除全部滥用风险。

[原文](https://openai.com/index/introducing-the-realtime-api)
