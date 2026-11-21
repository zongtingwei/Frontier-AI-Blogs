---
article_id: c1a2af93db54bfcf7c21
source_content_hash: 8a2f027e1247fa541a63f5691fcd679ce5ec637a5c0d4ab9b22d7d543119bd06
generated_at: '2026-11-21T03:16:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8a2f027e1247fa541a63
source_anchor: tests whether models can connect a molecule’s structure with experimental
  evidence to explain results
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:16:23+00:00'
  source_content_hash: 8a2f027e1247fa541a63f5691fcd679ce5ec637a5c0d4ab9b22d7d543119bd06
  reading_scope: full_text
---

# MedChemBench：评测AI药物化学推理能力的基准

博客介绍OpenAI发布的MedChemBench，一个评测AI在药物化学推理任务上的基准，包含99道题、来自117篇论文和专利的761个分子结构，考察分子结构重建、科学推理、化合物排序选择和性质预测四方面。评测11个GPT模型显示，GPT-6 Astra在xhigh推理设置下获得83.3%的得分，结构重建达95.4%，但化合物选择和数值性质预测仅得约一半分数。

**阅读价值：**了解该基准的构成与各模型在结构重建、证据解释、化合物选择和性质预测上的具体得分差距，可用于评估模型在药物化学推理任务上的能力边界及待改进方向。

**证据与限制：**结果基于历史文献的推理任务，不能证明模型能发现新药或改进实验室决策；无法排除模型对已发表来源的先验接触；每次作答为单次尝试，无工具、反馈或新实验。

[原文](https://openai.com/index/introducing-medchembench)
