---
article_id: a1ccfc5d54385dea5b81
source_content_hash: 9986de1d2583706035daf36c7297513fb450bdd5ee46261c5611df992058f4a2
generated_at: '2026-11-16T11:38:23+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9986de1d2583706035da
source_anchor: Previously, configuration data was static, but this update gives admins
  the flexibility to configure devices dynamically
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:23+00:00'
  source_content_hash: 9986de1d2583706035daf36c7297513fb450bdd5ee46261c5611df992058f4a2
  reading_scope: full_text
---

# 受管 iOS 应用配置新增用户与设备信息令牌占位符

博客介绍 Google 移动设备管理对受管 iOS 应用配置的扩展：管理员可使用令牌表示用户邮箱、设备序列号等用户或设备专属信息，使此前静态的配置能够按不同用户和设备动态适配。该功能建立在2024年5月推出的远程应用配置能力之上，并展示了在 XML 配置中使用令牌的示例；计划自2025年1月16日起向快速及定期发布域逐步推出，最长15天可见。

**阅读价值：**可用于构建复用的受管应用配置，在需要用户邮箱或设备标识的字段中使用占位符，支持按用户和设备差异配置。

**证据与限制：**当时覆盖 Business Plus、Enterprise Standard/Plus、Enterprise Essentials/Essentials Plus、Education Standard/Plus、Nonprofits、Frontline Starter/Standard 和 Cloud Identity Premium。原文未列出全部支持的令牌或应用兼容性要求。

[原文](https://workspaceupdates.googleblog.com/2025/01/token-placeholders-managed-ios-applications-mobile-device-management.html)
