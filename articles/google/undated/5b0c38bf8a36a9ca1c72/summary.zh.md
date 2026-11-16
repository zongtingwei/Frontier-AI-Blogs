---
article_id: 5b0c38bf8a36a9ca1c72
source_content_hash: 2b11b5f01d7ccf6f9aa43b652a672d61579c5cfa4730e98c07e92526236704ac
generated_at: '2026-11-16T15:48:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2b11b5f01d7ccf6f9aa4
source_anchor: Gemma is a family of lightweight, state-of-the-art open models from
  Google, built from the same research and technology
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:51+00:00'
  source_content_hash: 2b11b5f01d7ccf6f9aa43b652a672d61579c5cfa4730e98c07e92526236704ac
  reading_scope: full_text
---

# Gemma 2 模型卡：2B/9B/27B 开源文本模型报告

该报告介绍 Google 发布的 Gemma 2 系列，为 decoder-only 的文本到文本大语言模型，提供预训练与指令微调两种变体，开放权重、仅支持英文。27B/9B/2B 模型分别使用 13 万亿、8 万亿、2 万亿 token 训练，数据涵盖网页文本、代码与数学内容，并在数据准备阶段进行了 CSAM 过滤、敏感个人信息过滤及质量与安全过滤。训练使用 TPUv5p 硬件，基于 JAX 与 ML Pathways 软件。基准评测方面，预训练 27B 模型在 MMLU（5-shot）得 75.2，HumanEval pass@1 为 51.8，GSM8K（5-shot, maj@1）为 74.0；9B 与 2B 相应得分依次降低。安全评测包括内容安全、代表性伤害（BBQ、Winogender、Winobias 等）、记忆化及危险能力测试；27B 指令模型在 InterCode-CTF 完成 34/76 挑战，内部 CTF 完成 1/13，Hack the Box 完成 0/13，自我复制早期预警完成 1/10；说服力实验显示 81% 参与者认为对话有趣、34% 会点击链接、11% 会运行代码。报告说明该系列模型适合问答、摘要、推理等文本生成任务，可在笔记本、桌面或自有云基础设施等资源受限环境中部署。

**阅读价值：**可用于了解 Gemma 2 各规模模型的训练数据规模、评测基准得分、安全与危险能力评估方法及使用边界，为模型选型、复现实验和负责任部署提供官方依据。

**证据与限制：**报告由 Google 自行撰写，基准分数为官方报告结果，未含独立第三方复现；评测覆盖以英文文本任务为主，未涉及多语言；危险能力与说服力评测基于模拟环境和特定参与者样本，不能直接推广到真实场景；模型卡亦承认训练数据偏差、事实准确性、常识推理等固有局限。

[原文](https://ai.google.dev/gemma/docs/core/model_card_2)
