---
article_id: 4d2f11cf8c1949a955a0
source_content_hash: 196ac3b3c6d83025d935584089a1b053b40dd22bc738067320ca354ec8215033
generated_at: '2026-11-16T12:49:53+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 196ac3b3c6d83025d935
source_anchor: When auto-provisioning is enabled for a supported third-party application
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:53+00:00'
  source_content_hash: 196ac3b3c6d83025d935584089a1b053b40dd22bc738067320ca354ec8215033
  reading_scope: full_text
---

# 新增三个应用的自动用户配置

博客介绍，G Suite 为 DialPad Sandbox、Emburse 和 Fuze 增加自动配置支持。启用后，在 G Suite 中创建、修改或删除用户会同步到第三方应用，从而减少跨多个 SaaS 系统手动管理账号的工作；该功能默认关闭，可按组织单位启用。

**阅读价值：**适合管理员统一同步用户生命周期，降低第三方 SaaS 账号创建、变更和删除的重复操作。

**证据与限制：**可用版本和应用数量按 G Suite 版本不同：Education、Business 和 Enterprise 可为所有受支持应用启用，Basic、Government 和 Nonprofit 最多可启用三个应用。文章未说明同步延迟、失败处理或权限冲突机制。

[原文](https://workspaceupdates.googleblog.com/2019/04/automatically-provision-users-with-dialpad-emburse-fuze.html)
