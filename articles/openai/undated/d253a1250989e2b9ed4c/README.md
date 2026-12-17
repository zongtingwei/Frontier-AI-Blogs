# Long Lake 基于 Agents API 一天内上线专用智能体

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

博客介绍 Long Lake 在其 Nexus 平台内构建托管智能体方案，通过 OpenAI Agents API 驱动 Codex harness，同时将执行与编排保留在自有基础设施上。工程师只需数十行配置代码定义新智能体，即可继承流式、webhook、预热会话、隔离执行环境等完整生产栈，从想法到生产不到一天。官方报告称迁移一个智能体到 Agents API 架构后，错误率约降低 25%，p95 延迟降低 20%。

### 用途

了解如何用托管 harness 加配置化方式快速搭建面向多行业的专用智能体，以及托管基础设施与自控执行环境的权衡做法。

### 证据与限制

数据为 Long Lake 自报的单一用例结果，适用范围限于其 40 家服务类企业的场景；25% 和 20% 为单个智能体迁移前后的对比，不代表普遍效果。

[原文](https://openai.com/business/customer-stories/long-lake-agents-api)
