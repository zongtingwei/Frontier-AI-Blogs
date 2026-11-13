---
article_id: b8a75fb67d8179220690
source_content_hash: 3e5b0f66eda59a5905460db315b285d277ab29fb6f0f42087a0883fa827b16df
generated_at: '2026-11-13T06:32:15+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a3ffb437e93195
source_anchor: GPT‑Live‑1 handles listening and speaking in a single model, simplifying
  the voice layer.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过 API 中的 GPT‑Live‑1 构建更自然的语音体验

文章介绍当时向开发者推出的 GPT‑Live‑1 API，通过单一模型同时处理听与说，应对打断、停顿和背景噪声，并将深度推理及工具调用委派给后端模型。开发者可调整语气、语速和风格，结合转录、轮次检测及电话支持构建语音工作流。官方报告其 Full Duplex Bench 成绩较 GPT‑Realtime‑2.1 提高 30 个百分点；Speak 的早期评估报告学习者遭打断次数减少近 80%。

**阅读价值：**帮助语音产品团队理解前端对话与后端推理分工，并围绕插话处理、延迟、任务完成率和成本设计评估。

**证据与限制：**基准结果来自官方评测，部分成绩依赖指定后端模型和推理设置；Speak 的结果属于特定教学场景的早期评估。文中每分钟 0.05 美元仅指当时的前端语音层价格。

[原文](https://openai.com/index/introducing-gpt-live-1-in-the-api)
