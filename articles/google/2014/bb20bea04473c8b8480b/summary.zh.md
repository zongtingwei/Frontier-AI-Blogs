---
article_id: bb20bea04473c8b8480b
source_content_hash: 3e6a67e631e1571cea18644a57067843d52d1aa2483924000bc32d0717f5201f
generated_at: '2026-11-16T12:45:15+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 3e6a67e631e1571cea18
source_anchor: Admins can now configure multiple sets of authentication rules
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:15+00:00'
  source_content_hash: 3e6a67e631e1571cea18644a57067843d52d1aa2483924000bc32d0717f5201f
  reading_scope: full_text
---

# SMTP 中继服务多项功能增强

博客介绍当时 SMTP relay 服务新增多项功能：管理员可配置多套身份验证规则（如某 IP 始终放行、某 IP 要求 TLS 加密、某 IP 范围要求 SMTP AUTH）；新增基于 Google 应用专用密码的 SMTP AUTH 认证，仅面向已注册 Google Apps 用户；可为每个 IP 或 IP 范围添加文字描述；并可选择启用或停用批准中继的 IP 范围。

**阅读价值：**帮助管理员按 IP 来源精细化设置邮件中继的认证与安全策略，灵活管理接入规则。

**证据与限制：**SMTP AUTH 功能当时仅对已注册 Google Apps 用户开放；功能描述限于公告发布当时。

[原文](https://workspaceupdates.googleblog.com/2014/06/enhancements-to-smtp-relay-service.html)
