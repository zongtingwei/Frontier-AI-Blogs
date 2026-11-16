---
article_id: 9dfe7c814e8d45bae600
source_content_hash: f1c2bae12c0de6e2b25f1410669dda57e39b034661389a05373f21e131ade98e
generated_at: '2026-11-16T12:52:33+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f1c2bae12c0de6e2b25f
source_anchor: preventing their users from syncing corporate data on jailbroken iOS
  devices
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:52:33+00:00'
  source_content_hash: f1c2bae12c0de6e2b25f1410669dda57e39b034661389a05373f21e131ade98e
  reading_scope: full_text
---

# 保护受攻击 iOS 设备上的企业数据

Google Mobile Management 增加了检测越狱 iOS 设备并阻止其同步企业数据的设置。管理员需在 Admin console 的 Device Management > Advanced Settings > Security 中启用该功能，且必须先启用 iOS Advanced Mobile Management；设置默认关闭。设备还需安装 Google Device Policy 应用，应用会定期检查越狱状态并通知用户。

**阅读价值：**可作为移动设备管理中的越狱设备访问控制措施，降低企业数据同步风险。

**证据与限制：**该设置只适用于启用相应高级 iOS 管理并安装 Device Policy 应用的环境；博客说明的是访问控制能力，没有给出实际安全效果或误报数据。

[原文](https://workspaceupdates.googleblog.com/2017/12/protect-corporate-data-on-compromised-ios-device.html)
