---
article_id: 891b7e0bbf66f86d27b7
source_content_hash: 588a57e05f2c054b58ad32b46afe66171c6bb8d18abb7e9cfad5da342289dda2
generated_at: '2026-11-13T06:18:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: f3b1c1277a70dd
source_anchor: developers define a question and its allowed answers, then provide
  context as text, images, or native JSON.
validation: schema, Chinese text, exact source anchor, source version
---

# 用 Decisions API 构建响应更迅速的应用

文章介绍基于 GPT‑6 Luna 的 Decisions API，当时已正式开放，面向分类、路由和下一步行动等答案范围明确的任务，接收文本、图像和原生 JSON，返回概率、选项或评分。官方称其速度最高可达通过 Responses API 调用同模型的十倍，并新增 GPT‑Live 原生集成、提示缓存、美欧区域推理及单次最多400个问题，支持实时对话中的快速判断。

**阅读价值：**可用于识别应用中高频、答案有限的决策环节，并据此设计分类标签、判断条件或评分规则，再用真实业务样例检验表现。

**证据与限制：**十倍速度是官方报告的最高值，原文未提供完整测试条件或准确率对照；费用、区域支持和开放状态均为当时信息。

[原文](https://openai.com/index/decisions-api)
