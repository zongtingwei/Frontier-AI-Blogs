---
article_id: ad1141c55d7f8a7698c8
source_content_hash: 92aac8299de4d925817adf3e7d8a64234111e014df24fd259bdff79851490b34
generated_at: '2026-11-16T11:33:43+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 92aac8299de4d925817a
source_anchor: First, installers with only the “Enroll Google Meet hardware” privilege
  enroll the device with video calling turned off.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:43+00:00'
  source_content_hash: 92aac8299de4d925817adf3e7d8a64234111e014df24fd259bdff79851490b34
  reading_scope: full_text
---

# Google Meet 硬件新增视频通话开关与注册默认策略

博客介绍在管理控制台为 Meet 硬件增加设备级视频通话开关，并将日历拆为独立设置；管理员也可统一规定新注册设备的通话初始状态，默认仍为开启。该功能支持两阶段部署：安装人员仅凭注册权限登记关闭通话的设备，之后由具备设备管理权限的管理员在安全环境中启用；关闭通话的新设备会显示序列号或名称及短网址。

**阅读价值：**适合大规模或第三方硬件安装，将设备注册与允许加入会议分开管理。

**证据与限制：**当时面向拥有 Meet 硬件的所有 Workspace 客户，计划自2026年2月11日起逐步推出，最长15天可见；原文未提供安全效果测试，且新设备默认仍开启通话，需管理员配置关闭策略。

[原文](https://workspaceupdates.googleblog.com/2026/02/control-if-new-meet-hardware-join-calls.html)
