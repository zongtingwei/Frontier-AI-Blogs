---
article_id: 75e7c585dbc06517495e
source_content_hash: 7adf29e25ab9742e50792b20b75e661044ae5ec02bb599ee5e69c54c32bf405e
generated_at: '2026-11-16T12:49:04+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 7adf29e25ab9742e5079
source_anchor: We’re making it possible to issue digital certificates to iOS
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:04+00:00'
  source_content_hash: 7adf29e25ab9742e50792b20b75e661044ae5ec02bb599ee5e69c54c32bf405e
  reading_scope: full_text
---

# 通过 MDM 向移动设备分发证书

博客介绍了通过 Google Endpoint Management 的本地连接器向 iOS 和 Android 设备签发数字证书，使设备即使不连接企业网络也能进行安全访问。证书可用于识别和认证移动设备，以访问 G Suite、企业 Wi‑Fi 等资源；当时该功能面向 G Suite Enterprise、G Suite Enterprise for Education 和 Cloud Identity Premium 客户。

**阅读价值：**适合管理员为远程或新部署的移动设备分发身份凭证，支持其访问企业应用和网络资源。

**证据与限制：**功能要求使用 Google Endpoint Management 本地连接器，并不适用于 G Suite Basic、Business、Education、Nonprofits 或 Cloud Identity Free；博客未报告认证成功率或安全效果。

[原文](https://workspaceupdates.googleblog.com/2020/05/distribute-mobile-device-certificates-mdm.html)
