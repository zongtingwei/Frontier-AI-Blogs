---
article_id: 895529fb3964941c5d09
source_content_hash: 416c73e77966ed1dbb4564429e90d7e5de463a441f8b400f24182cc6c8d83340
generated_at: '2026-11-16T11:51:47+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 416c73e77966ed1dbb45
source_anchor: allow admins and end users who are group owners to restrict group memberships
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:47+00:00'
  source_content_hash: 416c73e77966ed1dbb4564429e90d7e5de463a441f8b400f24182cc6c8d83340
  reading_scope: full_text
---

# 群组成员限制功能正式开放

博客宣布此前开放测试的群组成员限制功能正式开放。管理员以及群组所有者和管理者可限制成员只能来自组织内部或外部，并按服务账号、用户或其他群组等成员类型进行限制；Cloud Identity Groups Memberships API 可用于检查成员状态和发现违规成员。

**阅读价值：**适合用来控制敏感群组的成员边界，并通过 API 检查现有成员是否符合组织规则。

**证据与限制：**功能仅适用于 Enterprise Standard、Enterprise Plus、Education Plus 和 Cloud Identity Premium；其他版本不在支持范围内。博客未说明违规成员的自动处理方式或审计结果。

[原文](https://workspaceupdates.googleblog.com/2021/12/configure-member-restrictions-for-groups.html)
