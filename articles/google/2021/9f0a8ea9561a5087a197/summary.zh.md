---
article_id: 9f0a8ea9561a5087a197
source_content_hash: adac95d29d1f32e12980afea7d20e68fb468198eb20fc11a73c61d0f2e9f44fb
generated_at: '2026-11-16T11:53:03+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: adac95d29d1f32e12980
source_anchor: When Meet detects a performance issue that is impacting call quality
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:53:02+00:00'
  source_content_hash: adac95d29d1f32e12980afea7d20e68fb468198eb20fc11a73c61d0f2e9f44fb
  reading_scope: full_text
---

# Google Meet 温和的质量通知与针对性建议

博客介绍 Google Meet 新增的通话质量辅助功能：检测到影响通话质量的性能问题时，会显示通知气泡并在'More options'菜单标记红点，用户可在'Troubleshooting & help'中查看详情。系统还会基于检测到的问题（如设备为省电而降低 CPU 速度）提供个性化排查建议，并提供一键快速操作，例如降低 CPU 或带宽占用、开启字幕辅助理解音频。建议依据电池电量、带宽与网络连接、是否正在演示等动态生成。

**阅读价值：**用户可据此在会议中实时发现质量问题并按建议快速调整设置，改善通话体验；功能无需管理员操作，自2021年6月1日起扩展推出。

**证据与限制：**通知和建议针对的是用户本地的性能与网络状况，反映当时的检测机制；具体建议内容因设备状态而异。

[原文](https://workspaceupdates.googleblog.com/2021/06/google-meet-gentle-quality-notifications-tailored-recommendations.html)
