---
article_id: a371227dcb57b54d908d
source_content_hash: e95300d0de6797fa73e0521bbdbc026014e4fc8af6d336d9d953cb42b294f0f5
generated_at: '2026-11-16T11:52:46+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e95300d0de6797fa73e0
source_anchor: automatically add SIP join information to new Calendar events
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:45+00:00'
  source_content_hash: e95300d0de6797fa73e0521bbdbc026014e4fc8af6d336d9d953cb42b294f0f5
  reading_scope: full_text
---

# 更便捷地从第三方视频会议系统加入 Google Meet 通话

博客介绍两项改进：使用第三方视频会议硬件加第三方日历服务时，用户可在设备上一键加入 Meet 通话；使用 Google Calendar 时，可自动将 SIP 会议代码添加到新日历活动中。此功能利用 Meet 支持的 SIP URI，让第三方硬件更容易找到并加入 Meet 通话，该功能发布时已面向所有域可用。

**阅读价值：**管理员可为会议室硬件配置与 Meet 的互通，减少手动输入 SIP 信息，提升第三方会议设备加入 Meet 的体验。

**证据与限制：**功能默认关闭，需下载安装 Pexip Infinity 网关、在管理控制台启用 Meet 互操作并选择长会议 ID；需要 Pexip 或其合作伙伴的网关许可证；仅对启用互操作的用户生效；最终用户无设置项。

[原文](https://workspaceupdates.googleblog.com/2021/03/join-google-meet-calls-from-third-party.html)
