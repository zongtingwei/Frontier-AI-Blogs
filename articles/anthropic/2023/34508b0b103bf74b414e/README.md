# Prompt engineering for Claude 长上下文召回：博客介绍两种提示技术

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-09-23

博客介绍针对 Claude 100K token 上下文窗口的定量实验，测试两种提升长文档问答召回的提示技术：先让模型在 scratchpad 中提取与问题相关的原文引句，再作答；以及在提示中加入若干取自文档其他部分的正确问答示例。实验用 2023 年 7 月 13 日（晚于训练截止）的政府公报拼接成 75K/95K token 文档，由 Claude Instant 1.2 自生成选择题测试。结果显示 scratchpad 引句在所有对比中均有帮助，上下文相关示例越多越好，通用知识示例无效；Claude 2 基线准确率从 0.939 提升到 0.961，错误减少 36%。

### 用途

为长文档问答提供可直接套用的提示工程做法：使用 scratchpad 引句、动态选择同文档示例、把指令放在提示末尾；文中实验代码在 Anthropic Cookbook 中可复现。

### 证据与限制

结论基于官方自建的“randomized collage”选择题评测，材料为一份政府公报，模型为 Claude Instant 1.2 与 Claude 2（当时版本）；测试文档为拼接片段而非真实完整文档；文档末尾段落加示例后性能可能下降，结果不代表其他文档类型或今天模型版本的通用表现。

[原文](https://www.anthropic.com/news/prompting-long-context)
