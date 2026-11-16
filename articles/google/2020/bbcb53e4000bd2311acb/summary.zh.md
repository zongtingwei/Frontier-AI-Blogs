---
article_id: bbcb53e4000bd2311acb
source_content_hash: 31812a166a9faf9b5b1c72df422c93806b634174be207204900b59a8bf3ee54a
generated_at: '2026-11-16T12:42:31+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 31812a166a9faf9b5b1c
source_anchor: the “Security Center” privilege was also checked by default
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:29+00:00'
  source_content_hash: 31812a166a9faf9b5b1c72df422c93806b634174be207204900b59a8bf3ee54a
  reading_scope: full_text
---

# Service Settings 委派管理员默认权限范围变更

博客介绍 G Suite 更改了拥有 Service Settings 权限的委派管理员的默认权限范围：此前分配该权限时会默认同时勾选 Security Center 权限，现在必须明确授予 Security Center。部分委派管理员可能因此失去安全中心访问权限，需由超级管理员在 Admin console > Admin roles 中重新授权。2020年2月3日起全面上线，对最终用户无影响。

**阅读价值：**域管理员可据此排查委派管理员失去安全中心权限的情况，并按需重新授予 Security Center 权限。

**证据与限制：**影响范围为拥有 Service Settings 权限的委派管理员；博客描述的是2020年2月的默认行为变更。

[原文](https://workspaceupdates.googleblog.com/2020/02/security-center-delegated-admin-service-settings.html)
