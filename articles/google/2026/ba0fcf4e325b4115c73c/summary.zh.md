---
article_id: ba0fcf4e325b4115c73c
source_content_hash: 29ecf9aabcfda8f2c5f3599139cb4651705ddec9919ce3770b76fb59ec159536
generated_at: '2026-11-19T03:45:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 29ecf9aabcfda8f2c5f3
source_anchor: AlphaGenome 2 identifies nearly twice as many variants that change
  gene expression in cells
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:45:35+00:00'
  source_content_hash: 29ecf9aabcfda8f2c5f3599139cb4651705ddec9919ce3770b76fb59ec159536
  reading_scope: full_text
---

# AlphaGenome 2：预测 DNA 变异如何影响特定人类细胞类型

DeepMind 发布下一代 DNA 序列模型 AlphaGenome 2，采用条件式架构，以 DNA 序列加上组织、细胞类型或状态作为输入，预测变异对基因表达、组蛋白修饰、染色质可及性和 DNA 甲基化的影响。模型基于超过 1.07 亿个细胞档案、覆盖 68 种组织训练，在 TenK10K 数据集上识别的因果变异约为上一代模型的近两倍（30% vs 16%）。它还能无需重训练直接适配新的单细胞 RNA-seq 数据，例如在 COVID-19 mRNA 疫苗研究中区分激活与静息 T 细胞的变异效应。

**阅读价值：**研究者可用该模型按特定细胞类型预测变异效应、弥合 GWAS 关联信号与靶基因及作用细胞的差距，并用预计算的变异分数缩小候选致病变异范围，辅助优先安排湿实验。非商业研究可通过 AlphaGenome API 使用，商业研究处于 Google Cloud 私测阶段。

**证据与限制：**模型性能基于 TenK10K 免疫细胞数据集和 IBD、COVID-19 等案例的计算复现，属计算预测而非湿实验验证；官方明确说明该工具仅限研究用途，未经临床或诊断验证与批准。

[原文](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease)
