---
article_id: b8a75fb67d8179220690
source_content_hash: 6ba29e8a53f6850315e6507e0d3d005b69bc26aa1b26c2e174faf40f48c15718
generated_at: '2026-12-19T06:31:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6ba29e8a53f6850315e6
source_anchor: improves Full Duplex Bench performance by 30 percentage points over
  GPT‑Realtime‑2.1
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:07+00:00'
  source_content_hash: 6ba29e8a53f6850315e6507e0d3d005b69bc26aa1b26c2e174faf40f48c15718
  reading_scope: full_text
---

# API 发布 GPT‑Live‑1：自然全双工语音模型

官方宣布在 API 中推出语音模型 GPT‑Live‑1，单模型同时处理听与说，替代传统 STT–LLM–TTS 链式架构，减少中断处理的延迟与脆弱衔接。它可将深度推理和工具调用委派给后端模型（如 GPT‑6 Astra 或第三方模型），开发者可通过系统提示控制语气、语速与风格，并原生提供 ASR 转写与响应文本、支持轮次检测和电话部署。官方评测称其 Full Duplex Bench 比 GPT‑Realtime‑2.1 提升 30 个百分点，配合 Astra（medium）在 Tau3 上排名第一；早期评估中语言学习应用 Speak 报告打断减少近 80%。价格前端的语音层为每分钟 $0.05。

**阅读价值：**了解全双工语音 agent 的架构简化思路、可委派后端模型的搭配方式（如高频任务用 Luna、复杂客服用 Astra）、定价，以及 Full Duplex Bench 和 Tau3 等语音 agent 评测的维度定义，可用于规划语音应用的技术选型。

**证据与限制：**评测分数和打断减少数据均来自 OpenAI 自报或客户早期评估，非第三方独立验证；Tau3 与银行任务成绩依赖特定后端配置（如 Astra medium、Terra low）；语音选项和语言支持仍在扩展中；页面还提供限时演示，功能随时间可能变化。

[原文](https://openai.com/index/introducing-gpt-live-1-in-the-api)
