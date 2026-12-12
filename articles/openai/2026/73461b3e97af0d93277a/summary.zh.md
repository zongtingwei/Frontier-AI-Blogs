---
article_id: 73461b3e97af0d93277a
source_content_hash: 73bc94b26bac2880efb97448408c98009cffa9af582d42703e1f53b306655540
generated_at: '2026-12-12T02:42:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 73bc94b26bac2880efb9
source_anchor: reducing API prices for Sol and Luna by 50% compared with their GPT-5.6
  promotional pricing
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:42:13+00:00'
  source_content_hash: 73bc94b26bac2880efb97448408c98009cffa9af582d42703e1f53b306655540
  reading_scope: full_text
---

# GPT-6 Sol 与 GPT-6 Luna 发布博客：更低成本的 GPT-6 系列模型

博客介绍 GPT-6 Sol 和 GPT-6 Luna 两款新模型，采用与 GPT-6 Astra 类似的训练方法，主打成本效率，API 价格较 GPT-5.6 对应型号降低50%。官方报告称 Sol 在 AutomationBench 得分33.2%，成本仅为 Claude Opus 5 的约9%；在 DeepSWE v1.1 得分68.8%，接近 Claude Fable 5 的69.9%且单任务成本低约80%。同时博客介绍提示缓存改进（缓存读取折扣90%）、事实性错误率约为前代一半，以及 Sol/Luna 在 ChatGPT Work、Codex 和 API 中的可用方式。

**阅读价值：**可用于了解当时 Sol/Luna 的定位、定价与各项评测结果，以及在 API 中优化提示缓存的具体工具和配置选项（如缓存诊断工具、显式断点、调整推理力度不破坏缓存）。

**证据与限制：**所有评测数据为 OpenAI 自报结果，竞争对手部分分数取自公开报告且存在口径差异（如 Claude Fable 5.1 成本未计入约40%任务的 Opus 5 回退成本）；事实性评测基于用户标记错误的非典型对话；对齐评测测试的是刻意设置的困难情境，不代表典型使用失败率；评测环境与生产版 ChatGPT 可能存在差异。

[原文](https://openai.com/index/introducing-gpt-6-sol-and-luna)
