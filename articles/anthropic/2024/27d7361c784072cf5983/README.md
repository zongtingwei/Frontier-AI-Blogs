# Clio：保护隐私的真实世界 AI 使用分析系统介绍

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-12-12

博客介绍 Anthropic 的 Clio（Claude insights and observations），一个自动化分析工具，通过提取对话特征、语义聚类、生成聚类描述和构建层级四个步骤（全程由 Claude 完成），在保护隐私的前提下分析 claude.ai 的真实使用模式。基于 100 万条对话的分析显示，Web 和移动应用开发类任务占比超过 10%，教学相关超过 7%，商业策略和运营接近 6%。博客还报告 Clio 用于辅助 Trust and Safety 工作，包括发现协调滥用账号网络、识别误报与漏报，以及在高风险事件（如 2024 年美国大选和 computer use 功能发布前）期间监测新兴风险。

### 用途

了解如何在大规模对话数据上做隐私保护的自动聚类分析（匿名化、聚合、最低频次阈值等设计），以及厂商如何用这类工具补充安全监测和策略执行；对设计类似的用户行为分析或内容审核系统有参考价值。

### 证据与限制

数据仅来自 claude.ai 的 Free 和 Pro 用户，可能与其他 AI 系统的使用情况不同；隐私保护效果依赖官方测试，博客承认可能存在未覆盖的隐私泄露风险；该系统当时仍在推广中，且明确不用于自动化执行动作。

[原文](https://www.anthropic.com/research/clio)
