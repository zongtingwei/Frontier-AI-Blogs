---
article_id: e634b3a1c43c2beb03b1
source_content_hash: f2a48a1cc596a16c89a064e7f086e53b7d4eb838ce9b613c6f15d5a1da698455
generated_at: '2026-11-16T12:42:08+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f2a48a1cc596a16c89a0
source_anchor: control apps using OAuth2 to access G Suite data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:07+00:00'
  source_content_hash: f2a48a1cc596a16c89a064e7f086e53b7d4eb838ce9b613c6f15d5a1da698455
  reading_scope: full_text
---

# G Suite 新增应用访问控制功能管理第三方应用数据访问

博客介绍 G Suite 管理控制台新增应用访问控制（app access control）功能，替换原有 API Permissions 功能，帮助管理员查找、评估并控制使用 OAuth2 访问 G Suite 数据的第三方和域名自有应用。管理员可查看应用详情（开发者支持邮箱、隐私政策等）、验证应用可信状态、设置信任或限制，并可限制对 Gmail、Drive 等服务 API 范围的访问。

**阅读价值：**为管理员提供具体操作路径（Admin Console > Security > App Access Control），便于审核用户授权的第三方应用、降低公司数据风险。

**证据与限制：**该功能不涵盖全域委托（domain-wide delegation）和服务账户，相关管理仍使用 Security 菜单中的 Manage API Client Access 页面；功能默认对所有 G Suite 域开启，自2019年11月21日起逐步推出（1至15天）。

[原文](https://workspaceupdates.googleblog.com/2019/11/manage-app-access-gsuite-data.html)
