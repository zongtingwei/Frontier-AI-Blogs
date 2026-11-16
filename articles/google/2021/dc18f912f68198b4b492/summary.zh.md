---
article_id: dc18f912f68198b4b492
source_content_hash: 4902c767520299dcd124c327a389f9898e92063a334dfd447d34fe14af34e55c
generated_at: '2026-11-16T11:27:47+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4902c767520299dcd124
source_anchor: For these features, the audio and language processing happens exclusively
  on your device.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:46+00:00'
  source_content_hash: 4902c767520299dcd124c327a389f9898e92063a334dfd447d34fe14af34e55c
  reading_scope: full_text
---

# Google 在 I/O 介绍隐私控制、密码保护与设备端计算

博客介绍当时 I/O 公布的隐私功能：删除最近 15 分钟搜索记录、相册加锁文件夹、地图位置记录提醒，以及 Android 12 权限时间线、摄像头和麦克风开关与大致位置共享。密码管理器新增导入、泄露提醒及部分网站的辅助改密功能；Android Private Compute Core 则让 Live Caption、Now Playing 和 Smart Reply 的音频与语言处理在设备本地完成。

**阅读价值：**可作为隐私设置界面、权限可见性、泄露密码处置流程和设备端 AI 处理方案的产品设计参考。

**证据与限制：**加锁文件夹当时先面向 Pixel，辅助改密限 Android 上受支持的网站和应用；设备端处理说明针对列出的功能，不能推广到全部 Google AI 服务，文中也未提供独立安全审计结果。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/our-work-keep-you-safe)
