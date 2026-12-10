# Claude 异步工具（async tools）发布说明

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-09

博客介绍 Anthropic 在 Messages API 正式推出 async tools，并在公测的 Claude Managed Agents 中提供。启用后应用可告知 Claude 某个工具结果稍后返回，Claude 无需等待即可继续其他工作，例如在 20 分钟测试套件运行期间撰写发布说明，测试完成后再分析失败。现有工具定义可保留，按每次调用决定结果是否延后返回。

### 用途

开发者可了解异步工具的适用场景（运行测试、分析大型数据集、跨多文档搜索）及启用条件：Claude Opus 4.8 及更新模型，支持 Messages API 与 Claude Managed Agents；可用平台包括 Claude Platform、AWS 上的 Claude Platform、Anthropic 托管的 Google Cloud 上的 Claude Models；Bedrock、Google 托管与 Microsoft Foundry 仅支持 Messages API。

### 证据与限制

这是产品发布公告，仅为官方介绍，不含性能数据或实际运行结果；异步工具仅在 Claude 有其他可并行工作时才有收益，且受模型版本和平台支持范围限制。

[原文](https://claude.com/resources/articles/async-tools)
