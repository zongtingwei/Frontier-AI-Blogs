---
article_id: 570a1880712614bb46bf
source_content_hash: 324184c71412abca5d4bd01ffe6679ca9051cc848b9f3299c84c8cef8567d750
generated_at: '2026-12-23T01:38:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 324184c71412abca5d4b
source_anchor: cut successful prompt injections by nearly 3x alongside existing safeguards
  in Gray Swan AI testing
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:38:55+00:00'
  source_content_hash: 324184c71412abca5d4bd01ffe6679ca9051cc848b9f3299c84c8cef8567d750
  reading_scope: full_text
---

# Google DeepMind 为 AI agent 引入实时安全监督机制

Google DeepMind 介绍其内置安全监督 agent，一种在 agent 动作执行前进行拦截检查的主动防御机制，结合规则代码、Open Source Insights 等 Google 工具与选择性 AI 推理。在 Gray Swan AI 对 Gemini 3.8 Flash 的测试中，该机制在现有防护基础上将成功的提示注入攻击削减近 3 倍；在 Google 内部实际工作流中，近 99% 的动作可无中断通过。

**阅读价值：**了解 agent 动作级安全防护的一种具体架构（规则过滤加选择性 AI 审查），以及提示注入防护和误拦截率的量化测试结果，可用于设计 agent 安全监督层。

**证据与限制：**提示注入削减倍数来自 Gray Swan AI 在 Gemini 3.8 Flash 上的测试；99% 通过率基于 Google 内部工作流，属厂商自报数据，博客为早期评估摘要，未给出方法细节。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/security-oversight-ai-agents)
