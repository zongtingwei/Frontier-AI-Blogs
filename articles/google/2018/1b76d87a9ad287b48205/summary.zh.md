---
article_id: 1b76d87a9ad287b48205
source_content_hash: c32d82e018f1b4bb6c1d16a417c2a29d36ef2a5021373bd00ea551a9b796ec75
generated_at: '2026-11-16T12:43:05+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c32d82e018f1b4bb6c1d
source_anchor: If a user doesn’t take action within 24 hours of receiving the notification
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:04+00:00'
  source_content_hash: c32d82e018f1b4bb6c1d16a417c2a29d36ef2a5021373bd00ea551a9b796ec75
  reading_scope: full_text
---

# 通过受管应用保护员工 iOS 设备上的企业数据

博客介绍当时针对启用高级移动设备管理的域，管理员可将 iOS 应用指定为“受管”：阻止应用数据备份到 iCloud、阻止未受管应用打开受管应用的文件，并可设置移除 MDM 配置文件时自动删除应用。用户需在 Google Device Policy 应用中确认；12 小时未处理会再次提醒，24 小时未处理则设备上任何位置都无法访问企业数据。管理状态同时影响受管应用中的个人和企业数据。

**阅读价值：**管理员可据此配置 iOS 应用白名单的受管选项，并了解用户通知时间线（12/24 小时）与访问限制后果。

**证据与限制：**为 2018 年公告，适用于已启用高级移动设备管理的域，扩展推出可能超过 15 天；将受管应用改为未受管需用户先移除 Device Policy Payload Profile。

[原文](https://workspaceupdates.googleblog.com/2018/08/secure-corporate-data-on-employee-ios-devices-with-google.html)
