# Anthropic 网络安全团队如何用 Claude Code 构建威胁检测平台

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-12

文章介绍 Anthropic 安全团队用 Claude Code 构建 CLUE，将日志、Slack、内部文档和代码等上下文接入告警初筛与自然语言调查，并通过编排子代理并行查询生成可审计摘要。团队自报误报告警比例从约三分之一降至7%；30天内自动执行约12,000次查询和27,000次工具调用，对应人工工作量估算为1,870小时。文章同时承认，检测准确性与人机互补效果仍在建立衡量机制。

### 用途

为安全运营团队提供连接内部业务上下文、自动富集告警、保留调查轨迹及限制工具与数据权限的设计参考。

### 证据与限制

结果来自 Anthropic 内部部署，人工耗时属于估算；未披露完整误报统计口径、漏报率或独立评估，主动威胁搜寻和多策略调查仍属规划或实验方向。

[原文](https://claude.com/resources/articles/how-anthropic-uses-claude-cybersecurity)
