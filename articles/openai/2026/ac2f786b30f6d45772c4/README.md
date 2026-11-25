# GPT‑6 系列模型展示内在蛋白质设计能力

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-24

博客介绍 GPT‑6 系列模型仅靠推理和代码即可设计蛋白质结构与序列，无需调用专用生物模型生成设计。计算评测中，其最新内部模型在 14 项蛋白质任务上多数与专用模型相当或更优；湿实验中，基于 GPT‑6.2 设计结构的 minibinder 在 5 个靶点上均出现结合证据（322 个设计中 35 个，10.9% 阳性），重设计的 minibinder 序列和抗体 loop 也保留了结合。模型也可通过提示词控制结合位点、螺旋/折叠数量等结构特征。

### 用途

了解通用语言模型在蛋白质主链生成、序列重设计、小分子对接（PoseBusters 数据集上 GPT‑6.2 达 93%，DiffDock‑L 为 50%）、motif scaffolding（43.7% 对 RFdiffusion 27.8%）等任务的量化表现，以及“能力边界参差”（完整结构预测仍远落后于 ESMFold2 的 0.93）这一评估框架，可用于对比通用模型与专用生物模型的适用场景。

### 证据与限制

湿实验中结合只是早期证据，特异性、稳定性、生物活性及治疗用途的安全性和有效性尚未验证；完整流程仍依赖 Boltz‑2、ESMFold2 等专用模型筛选候选，结果不表明 GPT 模型可零样本端到端生成全新 minibinder；部分基准高分可能反映记忆效应；与 RFdiffusion 的命中率比较受筛选严格程度和结合定义影响；博客为企业自报结果，细节见其预印本。

[原文](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities)
