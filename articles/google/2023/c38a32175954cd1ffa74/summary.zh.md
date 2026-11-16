---
article_id: c38a32175954cd1ffa74
source_content_hash: 8c57743fe0df6e8e6678bd4b0e0bdeebb3957e92f8faf934c0620661749feea1
generated_at: '2026-11-16T11:43:08+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 8c57743fe0df6e8e6678
source_anchor: When turned on, snippets will log the matched content that triggered
  a DLP violation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:08+00:00'
  source_content_hash: 8c57743fe0df6e8e6678bd4b0e0bdeebb3957e92f8faf934c0620661749feea1
  reading_scope: full_text
---

# DLP 违规事件支持敏感内容片段

管理员现在可以为 Drive、Chat 和 Chrome 的 DLP 事件启用 Sensitive Content Snippets。安全调查工具会记录触发违规的匹配内容起始字符和长度等信息，帮助管理员判断真实安全风险、识别误报并选择处理措施；该功能默认关闭。

**阅读价值：**安全调查人员可在查看 DLP 告警时获得触发内容的有限上下文，用于区分真实泄露风险与误报并决定后续处置。

**证据与限制：**启用前需授予相关管理员“view sensitive content”权限，只有超级管理员能隐藏或取消隐藏敏感数据；功能默认关闭，且仅对列出的 Workspace、Cloud Identity Premium 和 BeyondCorp Enterprise 客户开放。

[原文](https://workspaceupdates.googleblog.com/2023/12/data-loss-prevention-rule-violation-snippets.html)
