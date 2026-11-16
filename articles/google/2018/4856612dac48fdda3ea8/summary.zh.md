---
article_id: 4856612dac48fdda3ea8
source_content_hash: 15a62f5464fe894965c9cf9951c30b0d54c8403b566296185ada18bedb32fec7
generated_at: '2026-11-16T12:51:52+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 15a62f5464fe894965c9
source_anchor: Admins will be able to see the specific rule that was triggered to
  cause the email to enter Admin Quarantine
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:51:52+00:00'
  source_content_hash: 15a62f5464fe894965c9cf9951c30b0d54c8403b566296185ada18bedb32fec7
  reading_scope: full_text
---

# 改进 Admin Quarantine 的邮件审查信息

博客介绍 Admin Quarantine 界面新增隔离原因信息，帮助管理员更快判断处理方式。具备相应隔离访问权限的管理员可查看触发邮件进入隔离区的具体规则，以及适用时的匹配内容；该功能当时面向所有 G Suite 版本推出。

**阅读价值：**审查被隔离邮件时，可直接依据触发规则和匹配内容决定放行、删除或进一步调查，减少逐封排查成本。

**证据与限制：**新增信息仅对拥有“Access Admin Quarantine”或“Access restricted quarantines”权限的用户开放；原文未说明规则展示的完整程度、历史邮件覆盖或当前界面。

[原文](https://workspaceupdates.googleblog.com/2018/05/making-admin-quarantine-easier-quicker.html)
