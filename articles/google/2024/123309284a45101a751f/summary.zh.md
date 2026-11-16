---
article_id: 123309284a45101a751f
source_content_hash: ff4084dae24b557b7866989bcf9c18f9b49b36f0563edc2a6ad960812c5fcd81
generated_at: '2026-11-16T11:27:49+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ff4084dae24b557b7866
source_anchor: When you start using passkeys on a new device, you'll need to know
  either your Google Password Manager PIN
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:48+00:00'
  source_content_hash: ff4084dae24b557b7866989bcf9c18f9b49b36f0563edc2a6ad960812c5fcd81
  reading_scope: full_text
---

# Google 密码管理工具扩展通行密钥跨设备保存与同步

博客介绍，Google 密码管理工具当时将通行密钥保存功能从 Android 扩展至 Windows、macOS 和 Linux，ChromeOS 则处于 Beta 测试；保存后可自动跨设备同步。此前其他设备使用已存密钥需要通过 Android 扫描二维码，新方案引入 Google 密码管理工具 PIN，新设备可凭该 PIN 或 Android 屏幕锁访问已存密钥。官方称此机制提供端到端加密，连 Google 也无法访问；PIN 默认六位，也可改为更长的字母数字组合。

**阅读价值：**可用于理解跨设备通行密钥同步的使用流程，以及 Google 密码管理工具 PIN 与 Android 屏幕锁在新设备访问中的作用。

**证据与限制：**平台支持范围反映公告当时状态，ChromeOS 仅为 Beta 测试；文章没有提供加密实现细节或独立安全审计，不能据此判断所有设备和网站均兼容。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/google-password-manager-passkeys-update-september-2024)
