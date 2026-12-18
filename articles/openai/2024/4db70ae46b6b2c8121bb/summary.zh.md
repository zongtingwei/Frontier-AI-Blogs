---
article_id: 4db70ae46b6b2c8121bb
source_content_hash: e0e4bf4acec3c7d0f33db5dc699bfcd71e73c599eada801f74001a1210e4d7dd
generated_at: '2026-12-18T02:46:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e0e4bf4acec3c7d0f33d
source_anchor: GPT-4 was at least 10% more accurate than state-of-the-art ML models
  on a blended precision/recall metric
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:46:53+00:00'
  source_content_hash: e0e4bf4acec3c7d0f33db5dc699bfcd71e73c599eada801f74001a1210e4d7dd
  reading_scope: full_text
---

# Paradigm：用 GPT-4 解析医疗记录以加速临床试验入组

医疗公司 Paradigm（博客介绍）曾用按用例单独构建的领域 ML/NLP 模型从医疗记录中提取数据以匹配临床试验患者，但流程慢、负担重。改用 GPT-4 后，在专家标注的 golden 数据集上评测显示，混合 precision/recall 指标准确率比原有最先进 ML 模型至少提高 10%，模型验证所需专家医生时间减少约 90%，并支持多模态输入、长上下文与 HIPAA 合规。博客称平台可望每分钟评估数百名患者，而护士协调员每天约人工审查 50 名患者。

**阅读价值：**了解 GPT-4 替代逐一构建专用医疗 ML 模型的工程路径，包括评测方法（专家标注数据集）、准确率与人工验证时间的变化，以及通过 API 整合、合规支持等选型考量，可作为医疗文本提取系统选型与评估的参考。

**证据与限制：**准确率提升与效率数据来自 Paradigm 自报估计，尚未独立验证；对弱势患者筛选更公平的效果博客明确表示仍在验证中；每分钟数百患者的评估量为潜在能力描述，非已实现结果；博客为 OpenAI 发布的案例介绍。

[原文](https://openai.com/index/paradigm)
