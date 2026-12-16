---
article_id: c1a2af93db54bfcf7c21
source_content_hash: b2a58148fbd2329e419e9c810b46c2e85d0d12c4d7090c66490331995f8b56e3
generated_at: '2026-12-16T03:45:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b2a58148fbd2329e419e
source_anchor: a benchmark that evaluates AI models on reasoning tasks drawn from
  medicinal chemistry research
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:37+00:00'
  source_content_hash: b2a58148fbd2329e419e9c810b46c2e85d0d12c4d7090c66490331995f8b56e3
  reading_scope: full_text
---

# MedChemBench：测试 AI 在药物化学推理上的基准介绍

博客介绍 MedChemBench，一个由 99 道题组成的药物化学推理基准，题目取自 117 篇论文和专利，含 761 个分子结构，考察分子结构重建、科学推理、化合物排序选择和数值性质预测四类能力。在共享的 xhigh 推理设置下，GPT‑6 Astra 得分 83.3%，结构重建达 95.4%，但化合物选择与数值预测仅约一半；GPT‑5.6 Sol 为 58.2%。示例中 GPT‑5.6 系列在重建含 18 原子环的分子时出现缩环或断成两个片段等错误。

**阅读价值：**可用于了解该基准的题型构成与评分方式，以及各 GPT 模型在结构重建与性质预测上的具体强弱项，为评估 AI 辅助药物化学推理提供参照。

**证据与限制：**成绩不证明模型能发现新药或改进实验室决策；无法排除模型对已发表文献的预先接触；每题为单次作答，无工具、反馈或新实验；结果基于历史文献推理而非真实药物发现。分数为官方自报。

[原文](https://openai.com/index/introducing-medchembench)
