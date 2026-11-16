# Bard 通过隐式代码执行改进逻辑与数学回答

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-06-07

博客介绍 Bard 当时新增“隐式代码执行”：识别适合计算的提示，在后台生成并运行代码，再用结果作答，以弥补大语言模型偏重下一词预测、推理与数学较弱的问题。官方报告其内部挑战数据集中，计算类文字和数学题的回答准确率约提高30%；同次更新还可将生成表格直接导出至 Google Sheets。

### 用途

可用于理解语言模型与传统代码执行结合的工作机制，并参考其处理因数分解、增长率、字符串反转和表格导出的方式。

### 证据与限制

约30%的提升仅来自官方内部挑战数据集，未公开外部评测或完整测试设置。Bard 仍可能不生成代码、生成错误代码或未把执行代码纳入回答，因此不能保证结果正确。

[原文](https://blog.google/innovation-and-ai/products/bard-improved-reasoning-google-sheets-export)
