# 用 AutoML Tables 分析烘焙配方并生成“cakie”“breakie”混合新配方

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-01-05

博客作者收集数百个饼干、蛋糕、面包配方，统一换算为盎司并精简为主要原料，用 Google Cloud 的 AutoML Tables 训练模型根据配料量预测配方类别。模型能识别“混合”配方，作者据此命名并实际烘烤验证了 cakie（蛋糕-饼干混合）和 breakie（面包-饼干混合）。特征重要性分析显示黄油、糖、酵母和鸡蛋含量是区分品类的主要信号。

### 用途

展示无代码 AutoML Tables 处理表格数据的完整流程，附 cakie 和 breakie 两份配方卡片；特征重要性方法可借鉴用于理解类别差异。

### 证据与限制

模型结论基于数百份配方的小样本，口味验证为作者个人烘焙体验，非系统性感官评测。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/just-desserts-baking-ai-made-recipes)
