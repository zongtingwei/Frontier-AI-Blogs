---
article_id: 70fc25f205b157df07b0
source_content_hash: b3d2fd565c7fc39f01c325b8e259500d473ec8c2eee3db9079f31b7f147ef17b
generated_at: '2026-11-16T12:54:22+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b3d2fd565c7fc39f01c3
source_anchor: OAuth2 tokens issued for access to certain products will now be revoked
  when a user's password is changed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:22+00:00'
  source_content_hash: b3d2fd565c7fc39f01c325b8e259500d473ec8c2eee3db9079f31b7f147ef17b
  reading_scope: full_text
---

# 密码变更后自动撤销 OAuth2 令牌

博客介绍一项当时的安全策略：用户或管理员修改密码后，部分产品的 OAuth2 令牌会被撤销，设备和应用需重新认证才能继续访问数据。受影响示例包括 Gmail、Google Calendar、GASMO 及使用部分 Google APIs 的应用；所有密码变更方式都可能触发撤销。

**阅读价值：**适合管理员评估定期改密对移动设备、同步客户端和 API 应用的影响，并提前安排重新认证提示。

**证据与限制：**文末说明该发布后来于 2016 年 2 月取消，并于 2016 年 9 月 21 日公布修订版；受影响范围需以当时 Help Center 的端点和 scope 列表为准，博客未给出实际中断比例。

[原文](https://workspaceupdates.googleblog.com/2015/12/increased-account-security-via-oauth2.html)
