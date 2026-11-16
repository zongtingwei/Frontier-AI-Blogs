---
article_id: 0295f65dc9605086702b
source_content_hash: 349982794137fc60d356216094783c745cbe300195b66cce425dd9eacb5e78d6
generated_at: '2026-11-16T12:43:59+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 349982794137fc60d356
source_anchor: 'an agentless way to manage iOS devices: Basic Mobile Management'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:58+00:00'
  source_content_hash: 349982794137fc60d356216094783c745cbe300195b66cce425dd9eacb5e78d6
  reading_scope: full_text
---

# G Suite 推出免代理的 iOS 基础移动管理

博客介绍 Basic Mobile Management，一种无需 MDM 配置文件的 iOS 设备管理方式：管理员可强制屏幕锁、仅清除企业账户（不清除整台设备）、查看搜索和管理设备清单，且无需设置和定期续期 Apple Push Certificate。员工可像添加个人账户一样在个人设备上添加企业账户。需要更多限制、移动审计或应用管理的组织仍应使用 Advanced Mobile Management。

**阅读价值：**可帮助管理员在员工不愿在个人设备安装管理代理的场景下推行基本安全策略，降低部署门槛；同时明确免代理方式当时仅限 iOS。

**证据与限制：**免代理管理当时仅支持 iOS；Android 设备即使用基础移动管理仍需安装 Device Policy 应用。功能描述基于 2016 年 12 月官方博客。

[原文](https://workspaceupdates.googleblog.com/2016/12/manage-ios-devices-without-mdm-profiles.html)
