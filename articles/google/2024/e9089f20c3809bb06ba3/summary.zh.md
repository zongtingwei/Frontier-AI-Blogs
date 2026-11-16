---
article_id: e9089f20c3809bb06ba3
source_content_hash: 43f924cf84434339bd1f895e5c1cb23164997cd06ea0d4496fd1601c3b1e9812
generated_at: '2026-11-16T11:40:13+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 43f924cf84434339bd1f
source_anchor: The Label Manager interface is moving from a standalone UI into the
  Workspace Admin console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:40:13+00:00'
  source_content_hash: 43f924cf84434339bd1f895e5c1cb23164997cd06ea0d4496fd1601c3b1e9812
  reading_scope: full_text
---

# Google Admin console 改进标签管理

Google 将 Label Manager 从独立界面迁移到 Workspace Admin console 的 Security > Access and data control。原有 Badged 和 Standard 两类标签合并为统一类型，每个标签最多支持 10 个字段，其中一个可设为 Badged list；管理员还可设置标签优先级，决定同一文件有多个徽章时哪个徽章优先显示。

**阅读价值：**管理员可在统一控制台管理标签结构，并通过优先级控制多标签文件在仅支持显示单个徽章的界面中的展示结果。

**证据与限制：**这是管理界面和标签模型的产品更新，没有说明迁移过程、已有标签的具体转换影响或终端用户设置；功能仅在列出的 Workspace 版本中提供。

[原文](https://workspaceupdates.googleblog.com/2024/07/label-administration-in-admin-console.html)
