---
article_id: b3ea7164d8e5727b42ee
source_content_hash: cc3b159ebf660ec22e095ebee8d0376a623aed1e4c8576e6314481f3a774b8ef
generated_at: '2026-11-16T12:48:24+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: cc3b159ebf660ec22e09
source_anchor: Now, we’re going to migrate any rules you created in the legacy DLP
  system to this new system
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:24+00:00'
  source_content_hash: cc3b159ebf660ec22e095ebee8d0376a623aed1e4c8576e6314481f3a774b8ef
  reading_scope: full_text
---

# Drive DLP 规则迁移到新管理系统

Google 将把旧版 Drive 数据防泄漏（DLP）系统中的规则迁移到新系统，之后管理员应在新系统中创建和管理规则。管理员可在 2020 年 8 月 10 日前手动迁移；未迁移规则将自动迁移，过程只影响 Admin console 中的规则管理，不改变终端用户侧的执行方式。博客预计大多数客户在 8 月底前完成，少数客户在 9 月迁移。

**阅读价值：**管理员可借此规划 DLP 规则迁移、检查新系统中的高级策略和管理洞察，并安排迁移期间的规则维护窗口。

**证据与限制：**迁移仅面向拥有相应 DLP 管理权限的管理员和支持的 G Suite Enterprise、Education 版本；迁移期间旧系统规则最长可能有 24 小时不能修改，且该时间表属于 2020 年官方报告。

[原文](https://workspaceupdates.googleblog.com/2020/07/drive-dlp-rules-migration.html)
