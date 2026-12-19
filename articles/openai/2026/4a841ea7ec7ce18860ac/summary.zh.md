---
article_id: 4a841ea7ec7ce18860ac
source_content_hash: 53e4cb6b26c2f0be08d097a3d092928fead3aaf7cce3ba5dfb85538b4f2d907a
generated_at: '2026-12-19T06:31:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 53e4cb6b26c2f0be08d0
source_anchor: delivering more than 1000 tokens per second while remaining highly
  capable for real-world coding tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:56+00:00'
  source_content_hash: 53e4cb6b26c2f0be08d097a3d092928fead3aaf7cce3ba5dfb85538b4f2d907a
  reading_scope: full_text
---

# GPT‑5.3‑Codex‑Spark 研究预览：面向实时编码的低延迟小模型

OpenAI 发布 GPT‑5.3‑Codex‑Spark 研究预览，是首个为实时编码设计的模型，基于与 Cerebras 的合作，在 Cerebras Wafer Scale Engine 3 上运行，输出速度超过 1000 tokens/秒。模型面向 Codex 中的即时交互，做针对性编辑与逻辑调整，保持轻量工作风格，不自动运行测试。发布时为纯文本、128k 上下文窗口，向 ChatGPT Pro 用户提供，API 仅开放给少数设计伙伴；同时官方报告对全部模型降低了端到端延迟（每轮次开销降 80%、每 token 开销降 30%、首 token 时间降 50%）。

**阅读价值：**开发者可在 Codex 应用、CLI 和 VS Code 扩展中试用实时编码协作模式，并了解该博客介绍的低延迟服务架构与延迟优化手段；评测数字可作为模型选型参考。

**证据与限制：**仅限 ChatGPT Pro 用户的研究预览，API 只开放给少量设计伙伴；使用受独立限流约束，高峰期可能出现排队或访问受限。SWE-Bench Pro 与 Terminal-Bench 2.0 成绩为官方自报评测结果，用时为估算值；模型输出纯文本、上下文为 128k，安全评估结论是未达 Preparedness Framework 高能力阈值。

[原文](https://openai.com/index/introducing-gpt-5-3-codex-spark)
