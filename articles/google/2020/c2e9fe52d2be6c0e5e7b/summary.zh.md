---
article_id: c2e9fe52d2be6c0e5e7b
source_content_hash: f869ebc1beaebf4672ad3a00004d0e4f14288dad119ab7fc13e53649049c6952
generated_at: '2026-11-16T12:41:36+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f869ebc1beaebf4672ad
source_anchor: you can use a USB or NFC security key directly on an iOS device, without
  installing the Google Smart Lock app
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:36+00:00'
  source_content_hash: f869ebc1beaebf4672ad3a00004d0e4f14288dad119ab7fc13e53649049c6952
  reading_scope: full_text
---

# iOS 设备原生支持 NFC 和 USB 安全密钥登录 Google 账户

博客介绍 Google 在运行 iOS 13.3 及以上版本的 Apple 设备上启用对 W3C WebAuthn 的原生支持，用户可直接在 iOS 设备上使用 USB 或 NFC 安全密钥验证 Google 账户，无需安装 Google Smart Lock 应用。博客说明安全密钥是当时最强的两步验证形式，可帮助防范钓鱼，尤其适合企业高级保护计划用户。

**阅读价值：**iOS 用户可了解三种使用方式：在 iPhone 背面轻触带 NFC 的 Titan 安全密钥、通过 USB 端口或 Lightning 转 USB 相机适配器使用 USB 密钥，以及仍通过 Smart Lock 应用使用蓝牙密钥或手机内置安全密钥；并了解开启步骤（该功能默认关闭）。

**证据与限制：**原生支持要求 iOS 13.3 及以上版本；最终用户功能默认关闭需手动开启；公告引用的“最强两步验证”结论来自 Google 当时引用的研究，为厂商自述。

[原文](https://workspaceupdates.googleblog.com/2020/06/use-nfc-usb-security-keys-ios-google-apple.html)
