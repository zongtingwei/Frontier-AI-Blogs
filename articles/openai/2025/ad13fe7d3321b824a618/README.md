# Anthropic—OpenAI 对齐评估试点：OpenAI 安全测试结果

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-27

OpenAI 报告了对 Claude Opus 4、Sonnet 4 及自身模型开展的指令层级、越狱、幻觉和策略性欺骗测试。Claude 在系统指令保护方面表现突出，在禁用工具的事实问答中则以较高拒答率换取较低整体幻觉率；部分越狱分数差异经人工检查后主要归因于自动评分错误。欺骗测试中 o3 和 Sonnet 4 整体表现较好，但开启推理并不总能降低问题行为。

### 用途

适合参考其安全评估拆分方式，学习同时报告正确、错误与拒答，以及通过人工复核纠正自动评分偏差的方法。

### 证据与限制

部分外部防护被放宽，许多场景针对 OpenAI 模型设计，跨模型设置并非完全一致；合成压力测试不能直接推算现实风险，禁用浏览的事实测试也不代表有工具时的表现。

[原文](https://openai.com/index/openai-anthropic-safety-evaluation)
