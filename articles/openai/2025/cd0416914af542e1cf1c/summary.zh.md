---
article_id: cd0416914af542e1cf1c
source_content_hash: 27600722551a876533ab251c64a9238848631889fe593f8265f48cd5a9a6977e
generated_at: '2026-12-19T06:32:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 27600722551a876533ab
source_anchor: the newest, most cost-efficient model in our reasoning series, available
  in both ChatGPT and the API
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:45+00:00'
  source_content_hash: 27600722551a876533ab251c64a9238848631889fe593f8265f48cd5a9a6977e
  reading_scope: full_text
---

# OpenAI 发布 o3-mini 推理模型：主打低成本 STEM 推理

博客介绍 2025 年 1 月发布的 OpenAI o3-mini，定位为推理系列中成本最低的小型模型，专注科学、数学与编程。它是首个支持 function calling、Structured Outputs 和 developer messages 的小型推理模型，提供 low/medium/high 三档推理力度；不支持视觉任务。评测显示 medium 档在 AIME、GPQA、Codeforces 等基准上接近 o1，外部测试者 56% 偏好其回答胜过 o1-mini，重大错误减少 39%，响应速度快 24%（平均 7.7 秒对 10.16 秒）。

**阅读价值：**了解 o3-mini 发布时的性能数据、各档推理力度差异、API 可用范围（tier 3-5 开发者、Chat Completions/Assistants/Batch API）及安全评测方法（deliberative alignment），可用于对比当时小型推理模型的能力与延迟。

**证据与限制：**数据为发布时官方自报结果，FrontierMath 数字为临时性；SWE-bench Verified 结果基于固定 477 题子集。博客注明 o3-mini 现已在 API 中弃用，访问信息反映 2025 年 1 月发布时状态。

[原文](https://openai.com/index/openai-o3-mini)
