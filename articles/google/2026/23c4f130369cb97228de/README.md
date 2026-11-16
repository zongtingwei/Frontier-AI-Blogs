# Google Antigravity 智能体化学信息学：加速药物设计流程

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-03

博客介绍为 Google Antigravity 打造的 Cheminformatics Skills，该技能以 RDKit 为基础并连接 ChEMBL 和 PubChem，让智能体负责流程编排与科学推理，确定性化学工具执行分子计算。演示以肺癌 TKI 药物 crizotinib 到 lorlatinib 的刚性化策略为例，智能体在数分钟内从文献检索数千个化合物，进行匹配分子对分析、构建并验证活性预测模型（含时间序与骨架划分），并在约一小时内提出新的刚性化大环分子及合成路线。

### 用途

了解如何用智能体工作台整合文献数据提取、MMPA、分子机器学习建模与合成路线推荐，可用于加速药物发现中的假设生成与数据整理环节。

### 证据与限制

案例基于公开文献中的真实肺癌药物数据，效率对比为博客自述；博客明确指出稀疏数据、实验室间 assay 噪声和窄动态范围会限制模型预测精度，计算设计仅为可检验假设，所有分子仍需实验合成与验证。

[原文](https://deepmind.google/blog/agentic-cheminformatics-with-google-antigravity)
