---
article_id: 092d9d35bae3e56af983
source_content_hash: dad69011ed10fdee9a98bfb9e30ff5afa5743e6a583f187af10c462e716056b3
generated_at: '2026-11-16T12:44:23+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: dad69011ed10fdee9a98
source_anchor: we will be shutting down OAuth 1.0 (2LO) on
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:22+00:00'
  source_content_hash: dad69011ed10fdee9a98bfb9e30ff5afa5743e6a583f187af10c462e716056b3
  reading_scope: full_text
---

# Google 将于 2016 年 10 月 20 日关闭 OAuth 1.0 (2LO)

博客宣布 Google 将于 2016 年 10 月 20 日关闭 OAuth 1.0 (2LO)，此前 3LO 已于 2015 年 4 月 20 日停用，以专注支持更安全、更简单的 OAuth 2.0。推荐的迁移方式是使用带全网域授权的 OAuth 2.0 服务账号；未在截止日前迁移的应用将无法连接 Google，可能包括登录功能。文中区分了 2LO 与 3LO 的含义。

**阅读价值：**使用 OAuth 1.0 的开发者可据此确认截止日期、影响和推荐的迁移路径，并可在 Stack Overflow 的 google-oauth 标签下提问。

**证据与限制：**内容为 2016 年公告，针对当时的停用时间表；技术细节以官方迁移文档为准。

[原文](https://workspaceupdates.googleblog.com/2016/04/saying-goodbye-to-oauth-10-2lo.html)
