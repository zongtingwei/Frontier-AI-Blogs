---
article_id: a37099812ae70ad31140
source_content_hash: 987f12855514ae9ede9c8cd62f6049685f6aced0297723e4338e58c9859f78b0
generated_at: '2026-11-16T11:34:17+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 987f12855514ae9ede9c
source_anchor: These groups will be reclassified as external, but configured so that
  only admins can add external users
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:17+00:00'
  source_content_hash: 987f12855514ae9ede9c8cd62f6049685f6aced0297723e4338e58c9859f78b0
  reading_scope: full_text
---

# Google Groups 预告收紧内部与外部成员分类

博客预告，Google Groups 将收紧成员分类，关闭“允许组织外成员”的群组将仅容纳本组织成员，不再允许管理员添加、外部群组嵌套或历史遗留等例外。已有外部成员的此类群组将自动改为外部群组，但仅管理员可添加外部用户。API 默认创建内部群组，变更后向其添加外部成员将报错；公告建议更新脚本，并说明变更不早于2026年5月15日生效。

**阅读价值：**为管理员排查含外部成员的群组及自动化脚本提供迁移依据，可提前通过 Groups Settings API 调整目标群组设置。

**证据与限制：**这是面向所有 Workspace 客户的变更预告，原文没有确认实际上线日期。影响涉及 Groups 及其在 Gmail、Chat、Calendar 中的使用、管理控制台和相关 API，完整变更细节需参照另附文档。

[原文](https://workspaceupdates.googleblog.com/2026/02/new-internal-and-external-membership-classifications.html)
