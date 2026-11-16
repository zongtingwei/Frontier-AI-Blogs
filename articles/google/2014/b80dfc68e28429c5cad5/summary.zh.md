---
article_id: b80dfc68e28429c5cad5
source_content_hash: e42eaa72061a4110505c8d11a892fe690b5da081b2a046f80a897eab144ef169
generated_at: '2026-11-16T12:44:36+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e42eaa72061a4110505c
source_anchor: view ‘authorize’ and ‘revoke’ events for OAuth tokens within the Admin
  console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:35+00:00'
  source_content_hash: e42eaa72061a4110505c8d11a892fe690b5da081b2a046f80a897eab144ef169
  reading_scope: full_text
---

# OAuth 令牌审计报告提升管理员可见性与控制

博客介绍 2014 年 11 月 Google Apps 新增 OAuth 令牌审计报告，管理员可在 Admin console 的 Reports 部分和 Reports API 中查看令牌的“authorize”和“revoke”事件，此前只能查看当前令牌状态而无法访问变更日志。管理员可借此发现用户新安装的应用并通过 security tab 撤销访问，还可通过 Reports API 设置事件推送通知，并用 Directory API 撤销数据授权。

**阅读价值：**帮助域名管理员审计第三方应用的 OAuth 授权与撤销事件、配置事件告警并按需撤销授权，提升对第三方应用访问的管控。

**证据与限制：**属 2014 年历史功能发布，路径与 API 名称以当时博客为准；访问入口为 Reports -> Audit -> Token。

[原文](https://workspaceupdates.googleblog.com/2014/11/increased-visibility-and-control-with.html)
