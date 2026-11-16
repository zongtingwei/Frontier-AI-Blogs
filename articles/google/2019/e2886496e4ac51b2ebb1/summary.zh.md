---
article_id: e2886496e4ac51b2ebb1
source_content_hash: faf3906939aed63d03c065c175ade0858b105ee1b847a110b62f4b6a2dd75329
generated_at: '2026-11-16T12:42:32+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: faf3906939aed63d03c0
source_anchor: Android phone's built-in security key for multi-factor authentication
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:31+00:00'
  source_content_hash: faf3906939aed63d03c065c175ade0858b105ee1b847a110b62f4b6a2dd75329
  reading_scope: full_text
---

# Android 手机可作两步验证的内置安全密钥（beta）

博客宣布推出 beta 功能，允许将运行 Android 7.0（Nougat）及以上系统的手机内置安全密钥用于 G Suite 的多因素认证，作为抵御钓鱼攻击的主要两步验证方式。此前抵御密码钓鱼只能使用实体安全密钥（fob），此功能使用户现有手机即可充当安全密钥。

**阅读价值：**了解适用范围：面向 G Suite、Cloud Identity、GCP 客户及个人 Google 账号；需 Android 7.0+ 且带 Google Play Services 的手机，并兼容支持蓝牙的 Chrome OS、macOS X 或 Windows 10 设备上的 Chrome 浏览器；若组织已开启两步验证或安全密钥强制执行，手机安全密钥默认可用。

**证据与限制：**当时为 beta 功能，2019 年 4 月 10 日起对 Rapid 和 Scheduled 域名完整发布；博客称其增强钓鱼防护，但未提供具体效果的量化数据。

[原文](https://workspaceupdates.googleblog.com/2019/04/android-phone-security-key-2fa.html)
