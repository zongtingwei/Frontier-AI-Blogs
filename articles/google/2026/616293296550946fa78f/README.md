# Mass Spec Skills for Google Antigravity：用串联质谱鉴定分子结构

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-25

博客介绍 Mass Spec Skills，一套配合 Google Antigravity 使用的质谱领域技能，将 Gemini 的化学推理与社区开源质谱工具及公共化学数据库查询结合，从串联质谱（MS/MS）出发完成谱库检索、分子式推断、候选结构打分与碎裂路径验证。在 100 个来自 MoNA Enamine REAL 集合的基准谱上，加入 Skills 后三款模型（Gemini 3.8 Flash、4 Argon、4 Carbon）的准确识别率均约 97%，轻量模型接近前沿模型，并显著降低每轮生成的 token 数。示例中智能体用 SIRIUS 推断分子式、对 845 个 PubChem 同分异构体排序并通过尿素键中性丢失筛除高分错配，最终锁定 CID 137835447。

### 用途

可用于了解如何用智能体工作流自动解析未注释的 MS/MS 谱：包括谱库检索、分子式确认、同分异构体排序与碎裂证据报告的具体流程，以及各步骤工具（SIRIUS、MAGMa 等）的搭配方式；对需要批量注释代谢组学或天然产物谱图的研究者有操作参考价值。

### 证据与限制

基准仅覆盖 100 个公共谱库中已有参考谱的化合物，结果为官方自报；>90% 的结构预测准确率来自其合作方的内部评估，未含独立验证。镜像分子、某些近缘异构体及谱库中不存在的新分子无法仅凭 LC-MS/MS 谱区分或确认，需色谱保留时间、离子迁移或 NMR 等补充测量。

[原文](https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity)
