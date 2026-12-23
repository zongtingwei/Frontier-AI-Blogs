# GPT‑6 系列模型的内在蛋白质设计能力评测与湿实验验证

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-24

博客介绍 GPT‑6 系列模型在不调用专用生物学模型的情况下，仅凭推理和代码设计蛋白质结构与序列的能力。计算评测覆盖 minibinder 设计、motif scaffolding、指定折叠设计、分子对接、抗体结合预测和突变效应排序等任务；与 Onava 合作的实验室测试中，GPT‑6.2 设计的 322 个 minibinder 有 35 个（10.9%）对五个目标显示结合证据，重设计的 minibinder 序列与抗体结合环也多保留结合能力。官方报告指出完整蛋白结构预测仍是明显短板，且流程依赖 Boltz-2、ESMFold2 等专用模型筛选候选。

### 用途

可用于了解通用模型在蛋白质设计流程两个环节（主链生成与序列重设计）相对 RFdiffusion、ProteinMPNN 等专用模型的表现对比，以及结合自然语言约束（指定结合位点、螺旋/折叠数量、motif）控制结构设计的具体方法和实验数据，便于评估该类工作流程的适用环节。

### 证据与限制

结果尚未证明模型可在无专用模型辅助下端到端零样本生成 de novo minibinder；从序列预测完整蛋白结构的能力仍显著落后于专用模型（内部模型 TM-score 平均 0.38，ESMFold2 为 0.93）。部分基准高分可能反映记忆效应。实验室结果仅证明结合证据，未验证特异性、稳定性、生物活性及治疗安全性与有效性。

[原文](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities)
