# Claude Code将auto mode设为Pro、Max、Ultra和Team计划的默认模式

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-07

文章介绍Claude Code当时推进默认auto mode，以分类器审核工具调用、阻止高风险操作，减少逐项人工确认，并取消所列订阅计划的分类器额外费用。官方报告，在1,053名付费测试者参与的受控研究中，自动审核拦截89%的危险命令，人工审核仅拦截13.6%；另提供红队、提示注入测试及生产会话分析。文中也说明连续受阻会退回人工审批，并保留管理员配置与人工复核选项。

### 用途

为评估智能体权限模式提供具体比较维度：危险操作拦截、提示注入防护、权限疲劳和持续工作能力，并展示数据边界与强制拒绝规则的作用。

### 证据与限制

受控测试不等于真实事故率；生产分析只覆盖获准使用且被标记的会话，PR增量也不能证明因果。跨产品测试受版本和浏览器集成限制，零次成功攻击不代表零风险，页面上线范围还包含后续更新。

[原文](https://claude.com/resources/articles/auto-mode-default-in-claude-code)
