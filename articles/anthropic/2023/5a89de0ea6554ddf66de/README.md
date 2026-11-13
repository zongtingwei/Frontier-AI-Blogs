# 评估与缓解语言模型决策中的歧视

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-12-07

研究提出主动评估语言模型歧视风险的方法：由模型生成覆盖70类社会决策场景的提示，并系统改变其中的人口统计信息，比较模型决策差异。对 Claude 2.0 的测试显示，未干预时部分场景存在对特定群体的偏向或不利待遇，而精心设计提示可显著降低这些差异；研究同时公开了数据集和提示，涵盖尚未实际部署的假设用途。

### 用途

为开发者和政策研究者提供跨场景的歧视风险筛查思路，可参考其人口统计属性对照设计和提示干预评估方法。

### 证据与限制

证据来自模拟提示与特定模型，不等于真实融资、住房等决策中的公平性已经得到保证。作者明确不支持或允许模型用于文中研究的高风险自动决策。

[原文](https://www.anthropic.com/research/evaluating-and-mitigating-discrimination-in-language-model-decisions)
