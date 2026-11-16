---
article_id: 431c375138b0a6c282ab
source_content_hash: da59cee3b647210f2cdf3c6098fbbd7722444ac7f0407f248907065ad39bd7df
generated_at: '2026-11-16T11:39:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: da59cee3b647210f2cdf
source_anchor: Admins can now enable content sharing on personal Workspace accounts
  while preventing data sharing from corporate Workspace accounts on iOS devices
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:38+00:00'
  source_content_hash: da59cee3b647210f2cdf3c6098fbbd7722444ac7f0407f248907065ad39bd7df
  reading_scope: full_text
---

# Workspace 在 iOS 上增强账号级数据共享控制

管理员现在可以在 iOS 设备上允许个人 Workspace 账号共享内容，同时阻止企业 Workspace 账号向个人应用发送数据。管理员还可通过 managed configuration，阻止来自未知来源（通常是非 Google Workspace 应用）的数据共享到 Gmail、Drive、Docs、Sheets 和 Chat 等个人 Workspace 账号。相关开关位于 Admin console 的 iOS 数据共享设置中，默认关闭工作数据发送阻止功能。

**阅读价值：**适合企业按组织单位区分个人与企业账号的数据流向，限制工作数据进入个人或未知应用，并配合移动设备管理策略执行。

**证据与限制：**实际共享行为取决于管理员配置；原文未量化数据泄露风险下降幅度。功能范围限于列出的 Workspace 版本和 Cloud Identity Premium。

[原文](https://workspaceupdates.googleblog.com/2024/09/additional-ios-data-exfiltration-enhancements.html)
