---
article_id: 9af74277b8abc422d2e6
source_content_hash: 22177984501aa87fde91736da52d71ab0af652e0e5896e1b87b879ded9e48161
generated_at: '2026-12-04T12:16:48+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 22177984501aa87fde91
source_anchor: Only direct members count, so nested groups from your identity provider
  are ignored
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:48+00:00'
  source_content_hash: 22177984501aa87fde91736da52d71ab0af652e0e5896e1b87b879ded9e48161
  reading_scope: full_text
---

# Claude Enterprise 测试按组共享 Skills

博客介绍，Claude Enterprise 以 beta 形式支持向整个组共享 skill，项目此前已可按组共享；可共享对象为组织已有组，权限随成员变化，但只计算直接成员，忽略身份提供商的嵌套组。组默认仅管理员可见，管理员需配置发现、共享和成员可见权限，并在 Plugins & skills 中开启 Share with groups；使用自定义角色时，成员角色也须授权。

**阅读价值：**用于按组织组管理技能分发和访问，并明确管理员开启共享所需的设置。

**证据与限制：**功能当时处于 beta；嵌套组不计入访问，自定义角色还可能额外限制成员共享。

[原文](https://claude.com/changelog/share-projects-and-skills-with-groups)
