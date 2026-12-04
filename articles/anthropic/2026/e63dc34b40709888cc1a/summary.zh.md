---
article_id: e63dc34b40709888cc1a
source_content_hash: bbac4bb5af8869d616e954e33e3cb6dc983fedacaaa64ad6f5ccc0276979a38d
generated_at: '2026-12-04T12:15:57+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: bbac4bb5af8869d616e9
source_anchor: Monitor runs a command in the background and feeds each output line
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:56+00:00'
  source_content_hash: bbac4bb5af8869d616e954e33e3cb6dc983fedacaaa64ad6f5ccc0276979a38d
  reading_scope: full_text
---

# Monitor 工具扩展至三大云平台

博客当时介绍，Monitor 工具和插件监视器已支持 Amazon Bedrock、Google Cloud 与 Microsoft Foundry，并可在禁用遥测或非必要流量时运行。Monitor 在后台执行命令并把每行输出传回 Claude，使其能等待构建或部署并在事件发生时响应，而非休眠后反复检查；这些环境也会阻止长时间前台休眠。需要 Claude Code 2.1.310 或更高版本。

**阅读价值：**可用于持续跟踪构建和部署输出，让 Claude 根据实际事件继续处理，减少定时轮询。

**证据与限制：**仅说明当时所述云环境和版本中的功能支持，未提供可靠性、延迟或成本测试，也不代表其他提供商均可用。

[原文](https://claude.com/changelog/claude-code-monitor-on-cloud-providers)
