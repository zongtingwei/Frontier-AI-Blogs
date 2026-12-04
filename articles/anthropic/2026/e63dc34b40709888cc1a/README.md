# Monitor 工具扩展至三大云平台

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-23

博客当时介绍，Monitor 工具和插件监视器已支持 Amazon Bedrock、Google Cloud 与 Microsoft Foundry，并可在禁用遥测或非必要流量时运行。Monitor 在后台执行命令并把每行输出传回 Claude，使其能等待构建或部署并在事件发生时响应，而非休眠后反复检查；这些环境也会阻止长时间前台休眠。需要 Claude Code 2.1.310 或更高版本。

### 用途

可用于持续跟踪构建和部署输出，让 Claude 根据实际事件继续处理，减少定时轮询。

### 证据与限制

仅说明当时所述云环境和版本中的功能支持，未提供可靠性、延迟或成本测试，也不代表其他提供商均可用。

[原文](https://claude.com/changelog/claude-code-monitor-on-cloud-providers)
