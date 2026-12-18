---
article_id: e348e92308b875980759
source_content_hash: 6fbdefce97ec371400d5e31bf45e81381f6a7f2dbf54fe108047b5de71738c6c
generated_at: '2026-12-18T01:56:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6fbdefce97ec371400d5
source_anchor: all existing API developers with a history of successful payments can
  access the GPT‑4 API with 8K context
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:56:31+00:00'
  source_content_hash: 6fbdefce97ec371400d5e31bf45e81381f6a7f2dbf54fe108047b5de71738c6c
  reading_scope: full_text
---

# GPT-4 API 全面开放与旧 Completions API 模型弃用计划

博客宣布 GPT-4 API 向所有有成功付款记录的现有 API 开发者开放，提供 8K 上下文，并计划在本月底前向新开发者开放。官方同时公布旧 Completions API 模型的弃用计划：自 2024 年 1 月 4 日起，ada、babbage、curie、davinci 等基础模型将自动升级为 babbage-002 或 davinci-002，text-davinci-003 等模型需手动改为 gpt-3.5-turbo-instruct；旧 embeddings 模型需迁移至 text-embedding-ada-002，Edits API 用户需迁移至 GPT-3.5 Turbo。博客还介绍 Chat Completions API 已占 API GPT 用量的 97%，未来产品改进将集中于该接口。

**阅读价值：**帮助 API 开发者了解当时的 GPT-4 申请条件、8K 上下文限制，以及各类旧模型到新模型的对应关系和迁移截止日期，可用于制定升级或模型替换方案。

**证据与限制：**内容反映博客发布时的产品状态与计划，官方注明 ChatGPT API 名称已于 2024 年 4 月 24 日停用并指代 GPT-3.5 Turbo API；弃用日期、替代模型等以当时公告为准，不代表当前可用状态。

[原文](https://openai.com/index/gpt-4-api-general-availability)
