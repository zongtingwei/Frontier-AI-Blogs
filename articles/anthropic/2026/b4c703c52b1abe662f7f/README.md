# Opus 4.6 与 Sonnet 4.6 的 1M 上下文窗口正式发布

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-13

博客介绍 Claude Opus 4.6 和 Sonnet 4.6 的 1M token 上下文窗口正式可用：全部窗口按标准价格计费（Opus 4.6 每百万 token $5/$25，Sonnet 4.6 $3/$15），不再收取长上下文溢价，超过 200K token 的请求无需 beta header。媒体上限提升至每次请求 600 张图片或 PDF 页面，此前为 100。官方报告 Opus 4.6 在该上下文长度下 MRCR v2 得分 78.3%，并引用多家公司称压缩事件减少、代码审查与法律文档分析等工作流受益。

### 用途

帮助开发者评估在 Claude Platform、Amazon Bedrock、Google Cloud Vertex AI 和 Microsoft Foundry 上使用完整 1M 窗口的成本与接入方式；Claude Code Max、Ultra、Team 和 Enterprise 用户可在 Opus 4.6 会话中自动获得 1M 上下文，减少压缩与信息丢失。

### 证据与限制

内容为官方产品发布公告，MRCR v2 分数与客户效率改进均为自报或引用用户反馈，未经独立验证；定价与可用性以发布时为准。

[原文](https://claude.com/resources/articles/1m-context-ga)
