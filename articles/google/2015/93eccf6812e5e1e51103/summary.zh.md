---
article_id: 93eccf6812e5e1e51103
source_content_hash: 8bf9440f60de22bd7a447d8ebb7ecf40773b4718e869007b361d313bc26b8ef1
generated_at: '2026-11-16T12:53:28+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8bf9440f60de22bd7a44
source_anchor: enables developers to build admin tools that can perform role management
  programmatically
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:25+00:00'
  source_content_hash: 8bf9440f60de22bd7a447d8ebb7ecf40773b4718e869007b361d313bc26b8ef1
  reading_scope: full_text
---

# Google Apps Admin SDK 推出 Roles API，支持编程方式管理管理员角色

博客宣布推出 Roles API（Admin SDK Directory API 之一），此前管理员角色管理只能通过管理控制台界面完成，现在开发者可编程创建、分配和更新管理员角色。博客举例：第三方用户管理应用可按角色选择性展示功能（如创建/删除用户、重置密码），MDM 应用可依据登录受托管理员的权限展示相应管理功能，管理员还可编程生成角色分配报告。

**阅读价值：**供依赖 Admin SDK 构建内部工具的管理员和第三方工具开发者参考，用编程方式控制受托管理员在应用中的具体权限。

**证据与限制：**为当时的发布公告，API 能力以当年文档为准；博客未给出接口细节或代码示例。

[原文](https://workspaceupdates.googleblog.com/2015/10/google-apps-admin-sdk-introducing-roles.html)
