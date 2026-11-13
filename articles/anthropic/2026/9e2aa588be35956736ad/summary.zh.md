---
article_id: 9e2aa588be35956736ad
source_content_hash: 1494a927e6e8a91f2bbf8d8e605034a8debdb4352b24a8acace64d7a166e4a9b
generated_at: '2026-11-13T06:57:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 981f46b368a80c
source_anchor: The team reviews CLUE's dispositions and tracks disagreements, but
  they're still building the feedback loops
validation: schema, Chinese text, exact source anchor, source version
---

# Anthropic 网络安全团队如何用 Claude Code 构建威胁检测平台

文章介绍 Anthropic 安全团队用 Claude Code 构建 CLUE，将日志、Slack、内部文档和代码等上下文接入告警初筛与自然语言调查，并通过编排子代理并行查询生成可审计摘要。团队自报误报告警比例从约三分之一降至7%；30天内自动执行约12,000次查询和27,000次工具调用，对应人工工作量估算为1,870小时。文章同时承认，检测准确性与人机互补效果仍在建立衡量机制。

**阅读价值：**为安全运营团队提供连接内部业务上下文、自动富集告警、保留调查轨迹及限制工具与数据权限的设计参考。

**证据与限制：**结果来自 Anthropic 内部部署，人工耗时属于估算；未披露完整误报统计口径、漏报率或独立评估，主动威胁搜寻和多策略调查仍属规划或实验方向。

[原文](https://claude.com/resources/articles/how-anthropic-uses-claude-cybersecurity)
