# API 发布 GPT‑Live‑1：自然全双工语音模型

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-10

官方宣布在 API 中推出语音模型 GPT‑Live‑1，单模型同时处理听与说，替代传统 STT–LLM–TTS 链式架构，减少中断处理的延迟与脆弱衔接。它可将深度推理和工具调用委派给后端模型（如 GPT‑6 Astra 或第三方模型），开发者可通过系统提示控制语气、语速与风格，并原生提供 ASR 转写与响应文本、支持轮次检测和电话部署。官方评测称其 Full Duplex Bench 比 GPT‑Realtime‑2.1 提升 30 个百分点，配合 Astra（medium）在 Tau3 上排名第一；早期评估中语言学习应用 Speak 报告打断减少近 80%。价格前端的语音层为每分钟 $0.05。

### 用途

了解全双工语音 agent 的架构简化思路、可委派后端模型的搭配方式（如高频任务用 Luna、复杂客服用 Astra）、定价，以及 Full Duplex Bench 和 Tau3 等语音 agent 评测的维度定义，可用于规划语音应用的技术选型。

### 证据与限制

评测分数和打断减少数据均来自 OpenAI 自报或客户早期评估，非第三方独立验证；Tau3 与银行任务成绩依赖特定后端配置（如 Astra medium、Terra low）；语音选项和语言支持仍在扩展中；页面还提供限时演示，功能随时间可能变化。

[原文](https://openai.com/index/introducing-gpt-live-1-in-the-api)
