---
article_id: 2ffd7e8cb1f550c679e6
source_content_hash: 0aa53fc8862050f839094fd701f754be97f543c24f43a9991675fd5ad215f2b1
generated_at: '2026-11-16T13:15:02+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0aa53fc8862050f83909
source_anchor: a new benchmark built to evaluate how agents reason across visually
  complex files
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:15:01+00:00'
  source_content_hash: 0aa53fc8862050f839094fd701f754be97f543c24f43a9991675fd5ad215f2b1
  reading_scope: full_text
---

# 推出多模态知识代理基准MKA

Google与Artificial Analysis推出MKA（Multimodal Knowledge Agent）基准，用于评估代理处理视觉复杂文件并完成知识工作任务的能力。基准覆盖10个行业、83种职业和200项任务，每项任务配有多模态文件及约70项专家评分检查；评分按事实准确性占75%、视觉设计占25%，并在统一的Stirrup开源代理环境中运行。

**阅读价值：**可用于比较代理在图表、工程图、报告、演示文稿和表格等视觉知识工作中的能力、成本与交互效率。

**证据与限制：**200项正式评测任务保持私有，公开数据集仅含10项任务；自动评分器与领域专家评分一致率为博客所述结果，模型排名受任务、工具、回合预算和评分方法影响。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark)
