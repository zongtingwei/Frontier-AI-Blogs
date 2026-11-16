---
article_id: b5fc125fd1706435e23f
source_content_hash: 4c1d14c408f977d06d05d8249bb470bc510c145c6f990f1ffaa5c80c95278cac
generated_at: '2026-11-16T11:43:06+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4c1d14c408f977d06d05
source_anchor: integrating the Android Zero-Touch iFrame with the Admin console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:05+00:00'
  source_content_hash: 4c1d14c408f977d06d05d8249bb470bc510c145c6f990f1ffaa5c80c95278cac
  reading_scope: full_text
---

# 在 Admin console 直接配置 Android 零接触设备

Google 将 Android Zero-Touch iFrame 集成到 Admin console，管理员可直接为企业自有零接触设备设置 Workspace 配置，并关联或解除 Workspace 与零接触账户的绑定。一个 Workspace 账户可关联多个零接触账户，但一个零接触账户只能关联一个 Workspace 账户；设备会按配置注册到 Google endpoint management，用户即使恢复出厂设置也不能绕过。

**阅读价值：**管理员和企业移动管理伙伴可减少需要使用的门户和 API，并集中处理自动注册配置。查看设备清单、创建多个自定义配置或逐台设置时，仍应使用 Zero-Touch customer portal。

**证据与限制：**设备使用 CloudDPC 作为管理代理；公告仅说明指定 Workspace 版本和 Cloud Identity Premium 的可用性，未报告部署成功率或运营效果。

[原文](https://workspaceupdates.googleblog.com/2023/10/configure-android-zero-touch-devices-from-admin-console.html)
