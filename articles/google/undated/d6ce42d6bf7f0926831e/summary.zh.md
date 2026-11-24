---
article_id: d6ce42d6bf7f0926831e
source_content_hash: bfc7dc4b3c79155786631906d2bb0bdd41a8c658775f13e5cff27fd5d2be7487
generated_at: '2026-11-24T06:25:47+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bfc7dc4b3c7915578663
source_anchor: 'target four harm categories (sexually explicit, dangerous

  content, hate, and harassment). They are text-to-text, decoder-only large

  language models'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:25:47+00:00'
  source_content_hash: bfc7dc4b3c79155786631906d2bb0bdd41a8c658775f13e5cff27fd5d2be7487
  reading_scope: full_text
---

# ShieldGemma 1 模型卡：基于 Gemma 2 的安全内容审核模型系列

该报告介绍 ShieldGemma，一套基于 Gemma 2 构建、开放权重的英文文本到文本内容审核模型，含 2B、9B、27B 三种规模，覆盖四类危害：性相关内容、危险内容、仇恨言论和骚扰。输入为按特定模式拼接的提示词（含序言、待分类文本、安全政策描述和结语），模型以评分模式运行，输出以 "Yes" 或 "No" 起始的字符串，判断用户输入或模型输出是否违反给定政策；政策措辞区分 Prompt-only（输入过滤）和 Prompt-Response（输出过滤）两种用例。模型基于 Gemma 2 底座，在合成内部数据和公开数据集上微调，使用 TPUv5e 硬件、JAX 和 ML Pathways 训练。评测采用 Optimal F1 和 AU-PRC 指标，在内部 SG 数据集（Prompt 与 Response 分类）及 OpenAI Mod、ToxicChat 等外部数据集上与 OpenAI Mod API、LlamaGuard1/2、WildGuard、GPT-4 等对比，如 27B 版在 SG Prompt 上达 0.830/0.883，官方报告称在同规模开放模型中表现更优。

**阅读价值：**为需要内容审核的开发者提供模型选择依据：可按规模和延迟需求在三个版本中挑选，复用报告中给出的提示词模板和安全政策措辞搭建输入/输出过滤，并参考基准表对比替代方案（如 OpenAI Mod API、LlamaGuard）。

**证据与限制：**评测结果由 Google 自报，使用特定提示词模式；内容审核基准有限，训练与评测数据可能不代表真实场景。模型对用户自定义安全原则描述高度敏感，在需要理解语言歧义和细微差别时可能表现不可预测。模型仅支持英文，且需遵守 Google 禁止使用政策。

[原文](https://ai.google.dev/gemma/docs/shieldgemma/model_card)
