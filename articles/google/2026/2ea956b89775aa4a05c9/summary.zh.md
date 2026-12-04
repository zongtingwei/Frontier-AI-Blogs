---
article_id: 2ea956b89775aa4a05c9
source_content_hash: d823d2293b0b86f8a6edbc9fdc17ea3a996863991af403ecf0258d80c88a0d6d
generated_at: '2026-12-04T02:20:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d823d2293b0b86f8a6ed
source_anchor: Built on Gemma 4 and trained on an expanded body of clinical knowledge
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T02:20:34+00:00'
  source_content_hash: d823d2293b0b86f8a6edbc9fdc17ea3a996863991af403ecf0258d80c88a0d6d
  reading_scope: full_text
---

# MedGemma 2 发布：面向医疗 AI 开发者的开源模型

博客介绍 Google 发布开源医疗模型 MedGemma 2，基于 Gemma 4 并扩充临床知识训练，支持查询 FHIR 电子健康记录、生成临床评分计算代码、检索并引用医学文献和机构指南。提供 26B MoE 版（推理时仅激活 4B 参数）和面向手机等设备的 E4B 版。官方称 MedGemma 系列已下载超 1000 万次、衍生模型超 1000 个，并列出坦桑尼亚 Jacaranda Health、印度 AIIMS 等机构的应用案例。

**阅读价值：**开发者可据此了解该模型的工具调用、记录访问与指南引用能力，按部署场景选择 26B MoE 或 E4B 版本，并从 Hugging Face、Ollama、LiteRT-LM 等渠道获取。

**证据与限制：**模型设计需临床监督和本地验证，应用效果取决于各机构自行适配；应用案例为机构自述，本文未给出临床评测或疗效数据。

[原文](https://blog.google/innovation-and-ai/technology/health/medgemma-2)
