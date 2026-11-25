---
article_id: 7128c20c4d4366153056
source_content_hash: c2151962f92c1604460e37c3f8ea3af31718e5d82f871a5873600f792efe8da0
generated_at: '2026-11-25T01:23:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c2151962f92c1604460e
source_anchor: a benchmark consisting of 544 text and multimodal prompts across 20
  foundational subcategories
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T01:23:29+00:00'
  source_content_hash: c2151962f92c1604460e37c3f8ea3af31718e5d82f871a5873600f792efe8da0
  reading_scope: full_text
---

# Humanity's First Exam（HFE）：衡量 LLM 可靠性下限的技术报告

该报告介绍 Google DeepMind 等提出的 HFE 基准，用于测量大模型在基础简单任务上的可靠性下限，而非能力上限。基准含 544 个文本与多模态提示（136 个四提示任务族、20 个基础子类别），每个族由种子提示加三个逻辑等价变体组成，经人类评分（最终种子单人正确率 90.8%）与 QA 审核筛选。评测对每个提示采样 6 次，用 pass@4 与 family pass@4（能力上限）对比 pass4 与 family pass4（可靠性下限），并用 Gemini 3.1 Pro 确定性 autorater 判分。18 个前沿模型中，前五名 pass@1 达 96%–98%、family pass@4 达 100%，但 family pass4 平均仅 85.8%（80.5%–92.4%），Family Reliability Gap 为 7.6 至 80.1 个百分点；错误答案约 73% 集中于视觉感知（如定位误判 31%、物体计数 23%），提高推理努力对符号/文本任务帮助大，对视觉任务收益很小。人类与模型的难度排序呈负相关（Spearman ρ = −0.64）。报告发布 112 提示公共子集（CC-BY-4.0）与 Kaggle 排行榜，其余 432 提示作私有保留集。

**阅读价值：**可用于评估模型在重复采样与提示微扰下的一致性，识别视觉感知等可靠性短板；其 passk/family passk 指标方法与公开子集可直接复用于模型可靠性测试与部署前的稳定性验证。

**证据与限制：**种子与变体经对抗性筛选以诱发模型失败，不代表日常查询均匀样本；多数多模态图像为 Gemini 生成，不覆盖全部自然照片分布；判分依赖单一 Gemini 3.1 Pro autorater，可能存在同供应商偏差；人类基线仅覆盖种子提示的单次作答；失败归因由 LLM judge 标注，属近似估计且未经人工完整验证。结果为评测时点的模型表现，模型会随后续版本变化。

[原文](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf)
