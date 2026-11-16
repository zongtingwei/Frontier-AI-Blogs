---
article_id: 477df3235a434371e927
source_content_hash: a404ebe555a689a316f0d1f7eec27ca083a95b07ef6402210a21e85f66695647
generated_at: '2026-11-16T15:42:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a404ebe555a689a316f0
source_anchor: iteratively generates, verifies, and revises solutions end-to-end in
  natural language, leveraging a novel
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:14+00:00'
  source_content_hash: a404ebe555a689a316f0d1f7eec27ca083a95b07ef6402210a21e85f66695647
  reading_scope: full_text
---

# Aletheia 数学研究发现智能体技术报告

报告介绍 Google DeepMind 开发的数学研究智能体 Aletheia：基于 Gemini Deep Think，由生成、验证、修订三个子智能体迭代协作，全程以自然语言端到端运作，并大量使用 Google 搜索等工具，区别于 AlphaProof 等形式化系统。评测上，Aletheia 在 IMO-Proof Bench Advanced 取得 93% 得分（2026 年 2 月基座模型下达 95%），在内部 PhD 级基准 FutureMath Basic 上条件准确率超过 82%。报告列出多项研究成果：一篇完全无人工干预的论文（特征权计算）、一篇人机合作论文、在 Bloom 的 Erdős 猜想库 700 道开放题上部署后，200 个可判定候选解答中 68.5% 根本错误、31.5% 技术正确、仅 6.5%（13 个）有意义正确，其中 4 题为自主求解；在 FirstProof 十道研究级问题上答对 6 题。报告还提出“自主数学研究等级”与“人机交互卡”框架，并明确指出成功案例稀少、模型仍易产生引用幻觉与题意曲解。

**阅读价值：**了解自然语言智能体从竞赛数学迈向研究级数学的具体架构、推理时扩展规律数据、Erdős 问题的系统评测结果，以及 AI 数学贡献的分级与透明记录方法的参考实践。

**证据与限制：**所有结果基于 2025 年 11 月至 2026 年 2 月的 Gemini 基座模型，属官方自报评测，正确性由人工专家判定存在主观性；Erdős 问题的“新颖性”仅为上界，可能存在未发现的文献先例；Erdős 问题知识截至 2024-2025 年间，存在数据污染风险；报告明确说明 AI 尚不能稳定解决研究级问题，且多数自主结果在数学上较为初等。

[原文](https://arxiv.org/pdf/2602.10177)
