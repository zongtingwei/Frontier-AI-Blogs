---
article_id: 51dc669d61fe53872a4d
source_content_hash: 7f0f0162697203908228d555332ee0f15aa2a3f1677182cec0ff4094ed394e99
generated_at: '2026-11-16T11:52:56+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 7f0f0162697203908228
source_anchor: We’re adding the ability to set expirations for group memberships using
  the Cloud Identity Groups API
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:55+00:00'
  source_content_hash: 7f0f0162697203908228d555332ee0f15aa2a3f1677182cec0ff4094ed394e99
  reading_scope: full_text
---

# Google 群组成员资格到期功能开放 beta

博客介绍通过 Cloud Identity Groups API 可为群组成员资格设置到期时间，到期后用户将自动移出群组。该功能以公开 beta 形式提供，无需加入特定 beta 项目。管理员和群组所有者均可为新建及现有群组设置到期。

**阅读价值：**管理员可减少群组维护工作量，避免用户长期保留群组权限导致访问范围过宽；可与当时的 security groups 配合管理安全群组。

**证据与限制：**仅面向 G Suite Enterprise、G Suite Enterprise for Education 和 Cloud Identity Premium 客户，Basic、Business、Education、Nonprofits、Essentials 及 Cloud Identity Free 版本不可用。

[原文](https://workspaceupdates.googleblog.com/2020/09/membership-expiration-for-google-groups.html)
