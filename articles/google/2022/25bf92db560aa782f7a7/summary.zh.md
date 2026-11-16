---
article_id: 25bf92db560aa782f7a7
source_content_hash: b6c4d24a262f3fd525d7533d26d08f418218c594dc0b93239bdf840afe6cac52
generated_at: '2026-11-16T11:51:40+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b6c4d24a262f3fd525d7
source_anchor: configure and send group membership information as part of SAML responses
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:40+00:00'
  source_content_hash: b6c4d24a262f3fd525d7533d26d08f418218c594dc0b93239bdf840afe6cac52
  reading_scope: full_text
---

# 在出站 SAML 响应中发送群组成员信息

管理员现在可以配置 SSO，在用户通过 SAML SSO 登录应用时，将群组成员信息作为 SAML 响应的一部分发送。应用可以利用这些属性评估用户授权并实现其他业务逻辑；原有用户属性发送能力仍可配置。

**阅读价值：**适合需要按群组成员身份进行应用授权、访问控制或业务流程判断的组织。

**证据与限制：**该功能需要管理员配置群组成员映射和 SAML SSO；终端用户没有直接影响。博客所述功能从 2022 年 5 月 23 日起逐步推出。

[原文](https://workspaceupdates.googleblog.com/2022/05/group-membership-info-outbound-saml-responses.html)
