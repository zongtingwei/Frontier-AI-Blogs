---
article_id: c1a2af93db54bfcf7c21
source_content_hash: ac72f2a0d3c88f3558c68fc2427d91f05e4e9f9ffe32a4036a2dc9b5c4f73344
generated_at: '2026-12-01T04:38:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ac72f2a0d3c88f3558c6
source_anchor: a benchmark that evaluates AI models on reasoning tasks drawn from
  medicinal chemistry research
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:38:05+00:00'
  source_content_hash: ac72f2a0d3c88f3558c68fc2427d91f05e4e9f9ffe32a4036a2dc9b5c4f73344
  reading_scope: full_text
---

# MedChemBench：测试AI在药物化学推理能力的基准

博客介绍 MedChemBench，一个基于已发表药物化学研究的基准，包含 99 道题、来自 117 篇论文和专利的 761 个分子结构，评估模型重建分子结构、解释实验证据、排序选择化合物和预测性质四项能力。在 xhigh 推理设置下，GPT-6.2 Astra 得分 84.5%，GPT-6 Astra 83.3%，GPT-5.6 Sol 58.2%；GPT-6 Astra 在结构重建（95.4%）和证据解释上较强，但在化合物选择和数值性质预测上仅获约一半分数。

**阅读价值：**可用于了解当前模型在药物化学推理上的强项与短板：结构重建接近满分，但化合物选择和性质预测仍有明显差距，为评估或改进科研类模型提供参照题目和评分方式。

**证据与限制：**官方自报的模型评测结果，不能证明模型能发现新药或改进实验室决策；无法排除模型对已发表文献的先前接触；每题为单次无工具作答；基准基于历史文献推理而非真实药物发现流程。

[原文](https://openai.com/index/introducing-medchembench)
