# 在开发者控制台中改进提示词

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-10-14

文章介绍当时 Anthropic Console 的提示词改进器，通过增加推理步骤、统一和扩充示例、重写结构及预填助手消息来调整已有提示词。Workbench 同时支持结构化管理示例、生成合成示例，并在评估中加入理想输出；官方在特定测试中报告分类准确率提高30%、摘要字数遵循率达到100%，开发者还可根据测试反馈继续修改。

### 用途

为提示词迁移和迭代提供可参考的流程：整理示例、设定理想输出、评测，再针对失败案例反馈修改。

### 证据与限制

分类测试基于500篇维基百科文章，摘要字数测试仅涉及10篇；这些官方结果不能推广为所有任务的固定增益，客户迁移体验也非独立效率评测。

[原文](https://claude.com/resources/articles/prompt-improver)
