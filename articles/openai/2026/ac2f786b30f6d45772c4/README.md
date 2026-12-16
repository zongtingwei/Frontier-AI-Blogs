# GPT‑6 系列模型展示内在蛋白质设计能力

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-24

博客介绍 OpenAI 的 GPT‑6 系列模型仅用推理和通用代码即可设计蛋白质结构、序列及预测分子对接，无需调用专门生物学模型。计算评测中，最新模型在多数 14 项蛋白质任务上与专门模型相当或更好，但完整蛋白质结构预测仍明显落后（内部模型 TM-score 平均 0.38，ESMFold2 为 0.93）。与 Onava 合作的湿实验中，322 个 minibinder 有 35 个（10.9%）结合阳性；序列重设计的 minibinder 在 MDM2 达 85%（75/88）、VEGF-A 62%、PD-1 14%；抗体结合环重设计 182 个中 128 个（70%）显示结合。

### 用途

了解通用模型在蛋白质骨架生成、序列重设计、motif scaffolding、对接预测与突变效应排序等任务的具体表现和数据；湿实验流程（SolubleMPNN、ProteinMPNN 等专门模型辅助候选筛选）可用于理解如何将模型设计转化为可验证的实验室结果。

### 证据与限制

设计流程仍依赖 Boltz-2、ESMFold2 等专门模型筛选候选，未证明可端到端零样本生成 minibinder；序列推断类基准高分可能部分源于记忆化。结合证据限于结合阳性，未验证特异性、稳定性、生物活性或治疗效果；部分公开基准数据可能已在训练中见过。企业自报结果与预印本结论属参考价值。

[原文](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities)
