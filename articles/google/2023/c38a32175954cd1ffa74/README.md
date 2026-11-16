# DLP 违规事件支持敏感内容片段

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-12-06

管理员现在可以为 Drive、Chat 和 Chrome 的 DLP 事件启用 Sensitive Content Snippets。安全调查工具会记录触发违规的匹配内容起始字符和长度等信息，帮助管理员判断真实安全风险、识别误报并选择处理措施；该功能默认关闭。

### 用途

安全调查人员可在查看 DLP 告警时获得触发内容的有限上下文，用于区分真实泄露风险与误报并决定后续处置。

### 证据与限制

启用前需授予相关管理员“view sensitive content”权限，只有超级管理员能隐藏或取消隐藏敏感数据；功能默认关闭，且仅对列出的 Workspace、Cloud Identity Premium 和 BeyondCorp Enterprise 客户开放。

[原文](https://workspaceupdates.googleblog.com/2023/12/data-loss-prevention-rule-violation-snippets.html)
