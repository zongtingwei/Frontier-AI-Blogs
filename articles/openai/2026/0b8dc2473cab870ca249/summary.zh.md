---
article_id: 0b8dc2473cab870ca249
source_content_hash: 4b42b9c473ca6b657cae1188247c712bd3d8529c6effb9b4fef3466f3db37e1b
generated_at: '2026-12-23T01:39:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4b42b9c473ca6b657cae
source_anchor: GPT‑5.6 Sol, attains a pass rate of 28.7% at the highest reasoning
  level
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:50+00:00'
  source_content_hash: 4b42b9c473ca6b657cae1188247c712bd3d8529c6effb9b4fef3466f3db37e1b
  reading_scope: full_text
---

# OpenAI 发布 GeneBench-Pro：评测 AI 在计算生物学中的科学判断力

OpenAI 介绍 GeneBench-Pro，一个研究级基准，用于测试 AI 模型在计算生物学中处理模糊性和做出高阶判断的能力，覆盖基因组学、定量生物学和转化医学。基准包含 129 道题，分布在 10 个领域、21 个子领域；题目合成构造，官方掌握完整因果结构并直接模拟数据生成过程，可对正确性做确定性评分。测试时最强模型 GPT‑5.6 Sol 在最高推理档通过率 28.7%（Pro 模式 31.5%），远高于早期 GPT‑5 不足 5% 的水平；评审估计每题需人类专家约 20–40 小时完成。

**阅读价值：**可用于了解如何评测模型的“研究品味”（分析路径选择、假设修订、结果何时可用作决策依据），以及合成构造基准以避免多步生物题常见失效模式的做法；开源的 10 道代表题和案例研究可直接用于了解题目形式与失败模式，例如专家指出多数智能体在数据异常（如祖先样本交换）处理上不够谨慎。

**证据与限制：**模型成绩为博客发布时的官方报告，非当前状态；官方在开发中用 GPT 模型评测和加固题目，博客自述基准可能对 GPT 系不利，但存在开发商自评的偏差风险。博客称按当前进度该基准或将在年内饱和，且 AI 智能体仍远不可靠到能替代人类专家；通过率与人类专家耗时、推理成本对比均为博客自报，不涉及实际湿实验或临床验证。

[原文](https://openai.com/index/introducing-genebench-pro)
