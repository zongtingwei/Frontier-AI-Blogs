---
article_id: 073064dd194d4c43be22
source_content_hash: 3bb629ca51c48060311bcc5953b15b39cf2a67aa24fce78ed4e6abc8794cb8cc
generated_at: '2026-11-16T11:38:23+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3bb629ca51c48060311b
source_anchor: Google Meet hardware devices can now trust HTTPS certificates signed
  by a private certificate authority
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:23+00:00'
  source_content_hash: 3bb629ca51c48060311bcc5953b15b39cf2a67aa24fce78ed4e6abc8794cb8cc
  reading_scope: full_text
---

# Google Meet 硬件新增私有证书颁发机构信任配置

博客介绍 Google Meet 硬件可信任私有证书颁发机构签发的 HTTPS 证书，使触控控制器能够加载第三方会议室控制系统的用户控制界面，包括 Q-SYS 等系统。此前此类界面需要公共 CA 签发的证书，官方称新方式可减少相关签发成本与管理复杂性。该功能计划自2025年1月23日起逐步推出，最长15天可见；管理员负责配置，终端用户无需采取操作。

**阅读价值：**为部署第三方会议室控制界面的管理员提供私有 CA 证书方案，便于将相关 HTTPS 信任配置纳入组织管理。

**证据与限制：**当时适用于拥有 Google Meet 硬件的所有 Workspace 客户，但尚不支持 Android 设备。成本及复杂性降低属于官方定性描述，原文未提供量化对比或安全测试结果。

[原文](https://workspaceupdates.googleblog.com/2025/01/private-certificate-authorities-for-google-meet-hardware-devices.html)
