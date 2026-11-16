---
article_id: 622824935711b37cabe9
source_content_hash: eb804fb3988c15f0dc4e883884508f5f97865491e713106db5c9797b10291911
generated_at: '2026-11-16T11:34:30+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: eb804fb3988c15f0dc4e
source_anchor: file syncing will be paused when ransomware is detected.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:28+00:00'
  source_content_hash: eb804fb3988c15f0dc4e883884508f5f97865491e713106db5c9797b10291911
  reading_scope: full_text
---

# Google Drive 推出勒索软件检测与文件恢复测试版

博客介绍两项测试版功能：安装 Drive 桌面客户端的电脑检测到勒索软件后会暂停同步，并向用户和管理员发送通知；用户可批量将文件恢复至感染前的版本。两项功能默认开启，管理员可调整设置；检测提醒需要客户端 v114 或更高版本，旧版仍会暂停同步。管理设置于2025年9月30日起推出，检测与恢复功能于10月14日起逐步推出。

**阅读价值：**为管理员提供客户端升级、告警配置和批量恢复的部署依据，帮助规划勒索软件事件处理流程。

**证据与限制：**当时为测试版，原文未提供检测准确率或恢复成功率。文件恢复面向所有 Workspace 客户、Workspace Individual 订阅者和个人账号；检测仅面向 Business Standard/Plus、Enterprise Starter/Standard/Plus、Education Standard/Plus、Frontline Standard/Plus，实际使用取决于管理员设置。

[原文](https://workspaceupdates.googleblog.com/2025/09/ransomware-detection-file-restoration-google-drive.html)
