---
article_id: 5cad5135949d1913ac8f
source_content_hash: 0104311db2357ad45b7177adec7a0a5abe4b85d997d6064f8e408afb66914de7
generated_at: '2026-11-16T11:52:39+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0104311db2357ad45b71
source_anchor: the Admin console will create a completely new record with a new device
  ID
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:39+00:00'
  source_content_hash: 0104311db2357ad45b7177adec7a0a5abe4b85d997d6064f8e408afb66914de7
  reading_scope: full_text
---

# Google Meet 硬件设备重新注册流程调整

博客宣布自2024年7月17日起，Google Meet 硬件设备若未经先取消配置（deprovision）就重新注册，管理控制台将创建全新的记录和新设备 ID。旧记录仍会保留，管理员需手动取消配置该旧记录以释放其许可证；旧记录的设置不会自动迁移到新记录。

**阅读价值：**帮助 Meet 硬件管理员理解重新注册后的记录变化，提前规划新记录的产生并及时取消配置旧记录以释放许可证，避免许可证占用和设置丢失的意外。

**证据与限制：**适用于拥有 Meet 硬件设备的所有 Google Workspace 客户，功能可见性采用逐步发布（最多15天）；终端用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2024/07/google-meet-hardware-clearer-re-enrollment.html)
