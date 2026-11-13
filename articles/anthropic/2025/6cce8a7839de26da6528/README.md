# Anthropic API 新增智能体构建能力

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-22

文章介绍 Anthropic API 当时公测的四项能力：沙箱 Python 代码执行、远程 MCP 连接器、Files API，以及最长一小时的提示缓存。它们分别支持计算与可视化、外部工具接入、文件上传后跨对话复用，以及长流程中的上下文缓存，减少开发者自行搭建基础设施的工作。文章还说明工具定价、缓存选项，并以项目管理智能体展示组合使用方式。

### 用途

可作为数据分析或跨系统智能体的架构参考，帮助将计算、工具连接、文件管理和重复上下文成本分别纳入设计。

### 证据与限制

这些是当时的公测功能与价格说明；Files API 与代码执行的整合以将来时描述，缓存降本和延迟改善属于特定长提示场景的官方上限表述。

[原文](https://claude.com/resources/articles/agent-capabilities-api)
