---
article_id: ba562226725de1d8218d
source_content_hash: 50c4cbd55fbd59b029e3489576a5f7120a884bd65000d9d135835654c09602fd
generated_at: '2026-12-19T06:31:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 50c4cbd55fbd59b029e3
source_anchor: GPT‑Rosalind out-performs GPT‑5.5 at 27.5% vs. 25.1% on MedChemBench,
  while using 7.2% fewer tokens
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:29+00:00'
  source_content_hash: 50c4cbd55fbd59b029e3489576a5f7120a884bd65000d9d135835654c09602fd
  reading_scope: full_text
---

# GPT‑Rosalind 生命科学模型更新：MedChemBench、GeneBench、LabWorkBench 评测与插件发布

博客介绍 GPT‑Rosalind 生命科学研究专用模型的更新，结合 GPT‑5.5 的 agentic coding 与工具使用能力，增强药物化学和基因组学领域智能。官方评测显示：MedChemBench 得分 27.5% 对 GPT‑5.5 的 25.1%（少用 7.2% token）；GeneBench 准确率 21.6% 对 20.4%（少用 31% token）；LabWorkBench 得分 63.2% 对 55.8%。同时发布 Life Sciences Research 和 Life Sciences NGS Analysis 两个插件，可在 Codex 中完成证据检索、生物信息学执行（如 scRNA-seq QC、bulk RNA-seq FASTQ QC），并提供序列、比对、结构交互查看器。

**阅读价值：**了解该模型在药物化学、基因组学与湿实验协议辅助三类任务上的官方评测基准、具体数字对比和 token 效率；可用插件示例（ctDNA 突变分析聚焦 KRAS G12C、scRNA-seq QC、bulk RNA-seq QC）理解从推理到可执行工作流的落地方式，以及 trusted-access 准入条件。

**证据与限制：**所有评测结果为 OpenAI 自报的企业评测数据，MedChemBench、GeneBench、LifeSciBench 由官方设计，LabWorkBench 使用专有数据声称无污染但未经第三方独立验证；博客未报告湿实验验证或临床结果。模型通过 trusted-access 计划仅面向符合条件的组织提供，2026 年 10 月 5 日起执行公开定价。Novo Nordisk 的合作为企业自述愿景，未给出具体成效数据。

[原文](https://openai.com/index/introducing-new-capabilities-to-gpt-rosalind)
