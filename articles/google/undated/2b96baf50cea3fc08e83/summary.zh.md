---
article_id: 2b96baf50cea3fc08e83
source_content_hash: 91546b549011c193df15d699927c6174ea45be4c5ffe9e30efb0fb214b8fe0ce
generated_at: '2026-11-24T06:26:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 91546b549011c193df15
source_anchor: totaling 6 trillion tokens. Here are the key components
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:26:00+00:00'
  source_content_hash: 91546b549011c193df15d699927c6174ea45be4c5ffe9e30efb0fb214b8fe0ce
  reading_scope: full_text
---

# Gemma 1 模型卡：2B 与 7B 开放权重文本模型技术报告

该报告介绍 Google 当时发布的 Gemma 1 系列模型：基于 Gemini 同源技术构建的轻量级文本到文本、decoder-only 大语言模型，提供开放权重的预训练（PT）与指令调优（IT）两类变体，支持问答、摘要、推理等文本生成任务。训练数据共约 6 万亿 token，主要来自英文网页文本、代码和数学文本，并经过 CSAM 过滤、敏感个人信息过滤及质量与安全过滤。训练硬件为 TPUv5e，软件使用 JAX 与 ML Pathways，采用单一控制器编排训练流程。基准评测显示预训练 2B 与 7B 在 MMLU（5-shot）分别为 42.3 和 64.3，GSM8K（maj@1）为 17.7 和 46.4，HumanEval pass@1 为 22.0 和 32.3，平均分 44.9 与 56.4。安全评测涵盖内容安全、代表性伤害（BBQ、Winogender、Winobias 等）、记忆化及 CBRN 等大规模风险，报告称结果符合当时内部政策阈值，并列出 Gemma 1.0 与 1.1 IT 版本在 RealToxicity、TruthfulQA、BBQ 等基准的数值。

**阅读价值：**可用于查阅 Gemma 1 各规格模型的训练数据构成、数据清洗方法、硬件与软件栈，以及能力基准和安全基准的具体数值，作为当时模型选型或复现对比的参考依据。

**证据与限制：**报告为发布时的官方自报结果，数据截至撰写时，不代表模型当前状态；基准评测数值依赖特定 shot 设置与数据集，不等于真实任务表现；安全评测含人工评估与内部红队测试，结果称符合内部政策阈值但未提供完整细节；训练数据以英文为主，多语言能力未详述；报告承认模型可能生成错误或过时的事实性内容，且在开放性复杂任务和常识推理上存在局限。

[原文](https://ai.google.dev/gemma/docs/core/model_card)
