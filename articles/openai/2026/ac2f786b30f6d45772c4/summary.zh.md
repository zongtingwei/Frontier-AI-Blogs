---
article_id: ac2f786b30f6d45772c4
source_content_hash: 35d556011d82733a3f90d7d92093b0753c80b749a539e3633512417120b46b23
generated_at: '2026-12-16T03:45:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 35d556011d82733a3f90
source_anchor: design new protein shapes and the sequence of their chemical building
  blocks using only reasoning and code
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:38+00:00'
  source_content_hash: 35d556011d82733a3f90d7d92093b0753c80b749a539e3633512417120b46b23
  reading_scope: full_text
---

# GPT‑6 系列模型展示内在蛋白质设计能力

博客介绍 OpenAI 的 GPT‑6 系列模型仅用推理和通用代码即可设计蛋白质结构、序列及预测分子对接，无需调用专门生物学模型。计算评测中，最新模型在多数 14 项蛋白质任务上与专门模型相当或更好，但完整蛋白质结构预测仍明显落后（内部模型 TM-score 平均 0.38，ESMFold2 为 0.93）。与 Onava 合作的湿实验中，322 个 minibinder 有 35 个（10.9%）结合阳性；序列重设计的 minibinder 在 MDM2 达 85%（75/88）、VEGF-A 62%、PD-1 14%；抗体结合环重设计 182 个中 128 个（70%）显示结合。

**阅读价值：**了解通用模型在蛋白质骨架生成、序列重设计、motif scaffolding、对接预测与突变效应排序等任务的具体表现和数据；湿实验流程（SolubleMPNN、ProteinMPNN 等专门模型辅助候选筛选）可用于理解如何将模型设计转化为可验证的实验室结果。

**证据与限制：**设计流程仍依赖 Boltz-2、ESMFold2 等专门模型筛选候选，未证明可端到端零样本生成 minibinder；序列推断类基准高分可能部分源于记忆化。结合证据限于结合阳性，未验证特异性、稳定性、生物活性或治疗效果；部分公开基准数据可能已在训练中见过。企业自报结果与预印本结论属参考价值。

[原文](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities)
