---
article_id: 402e4cf4a0dd101e5edb
source_content_hash: f4a556dd1155c7ad80f3a6f66cad89b139c420fb9a98195326906f0b02a4711e
generated_at: '2026-12-19T06:32:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f4a556dd1155c7ad80f3
source_anchor: On the Big Bench Audio eval measuring reasoning capabilities, `gpt-realtime`
  scores 82.8%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:16+00:00'
  source_content_hash: f4a556dd1155c7ad80f3a6f66cad89b139c420fb9a98195326906f0b02a4711e
  reading_scope: full_text
---

# gpt-realtime 语音模型与 Realtime API 正式发布

博客介绍 gpt-realtime 语音到语音模型及 Realtime API 正式可用，支持远程 MCP 服务器、图像输入和 SIP 电话接入。官方报告模型在 Big Bench Audio（82.8% vs 65.6%）、MultiChallenge（30.5% vs 20.6%）、ComplexFuncBench（66.5% vs 49.7%）上较 2024 年 12 月模型提升，并新增 Marin 和 Cedar 两个声音，价格较 gpt-4o-realtime-preview 降低 20%（音频输入 $32/1M token、输出 $64/1M token，缓存输入 $0.40）。

**阅读价值：**了解生产级语音 agent 的能力变化与评测数据，以及 MCP、图像输入、SIP、可复用 prompt 等集成方式；对长会话可设置 token 上限并截断多轮对话以降低成本。

**证据与限制：**评测分数为 OpenAI 内部评估结果，MultiChallenge 与 ComplexFuncBench 由官方将文本题目转换为音频版本；评测数据来自官方自报，非第三方验证。

[原文](https://openai.com/index/introducing-gpt-realtime)
