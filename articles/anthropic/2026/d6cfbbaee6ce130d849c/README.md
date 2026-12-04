# 输入 ultrathink 可将单轮提升至 xhigh 强度

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-26

博客当时介绍，在终端输入 `ultrathink`，可通过 Claude API 将 Claude Opus 5.5、Sonnet 5.5、Haiku 5.5 和 Fable 5.1 的当前一轮提升至 `xhigh` 强度，不改变会话设置；在 Claude 工作时输入，则提升该轮剩余部分。该功能要求 Claude Code 2.1.311 或更高版本。该词仅在可提升强度时显示彩虹色，被引用、属于文件路径或受较低强度上限限制时不可用；在 Amazon Bedrock 等不支持的提供商上应直接设置强度级别。

### 用途

适合临时提高某一轮任务的处理强度，同时保留原会话配置，并可根据颜色判断命令是否生效。

### 证据与限制

仅适用于原文列出的模型、Claude API 和指定版本，部分提供商不支持；原文未比较输出质量、速度或成本。

[原文](https://claude.com/changelog/claude-code-ultrathink)
