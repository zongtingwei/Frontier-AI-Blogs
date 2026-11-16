---
article_id: 778c112521f798ded549
source_content_hash: 2ea5cd89bd1d0fe7c9aba8d867db490d13ecc0e2bfbae7d4c299c1d7450f4cfe
generated_at: '2026-11-16T12:44:25+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2ea5cd89bd1d0fe7c9ab
source_anchor: Service Accounts and OAuth 2.0 tokens are now used for data migration
  authorization
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:24+00:00'
  source_content_hash: 2ea5cd89bd1d0fe7c9aba8d867db490d13ecc0e2bfbae7d4c299c1d7450f4cfe
  reading_scope: full_text
---

# Google Apps Migration for Microsoft Exchange（GAMME）版本更新

博客介绍当时发布的GAMME更新：迁移授权改用Service Accounts和OAuth 2.0令牌（替代OAuth 1.0），邮件迁移与标签创建改用Gmail API（替代Email Migration API v2和Email Settings API），保留标签加下划线前缀，并改进对不存在用户或授权问题的检测。同时修复了长标签名导致崩溃、Deleted Items子文件夹消息未正确标记为Trash等多项问题。

**阅读价值：**帮助管理员了解GAMME从Exchange迁移到Google Apps时的授权与API变更、标签命名规则及已修复问题，便于规划迁移和排查。

**证据与限制：**基于2015年官方公告，功能状态为当时情况；影响范围仅限管理员，1-3天内完成全量发布。

[原文](https://workspaceupdates.googleblog.com/2015/11/updated-version-of-google-apps.html)
