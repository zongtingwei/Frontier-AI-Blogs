---
article_id: ae46a5518660a699ef99
source_content_hash: ae7625340d0bbc7cbda145485d4394b127c387b75eab5ffdb6eb69df430113bd
generated_at: '2026-11-16T11:09:54+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ae7625340d0bbc7cbda1
source_anchor: automatically capture and include screenshots of presented content
  directly in the meeting notes document
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:54+00:00'
  source_content_hash: ae7625340d0bbc7cbda145485d4394b127c387b75eab5ffdb6eb69df430113bd
  reading_scope: full_text
---

# Google Meet 会议记录新增自动截取演示画面截图

博客介绍 Google Meet 的“Take notes for me”功能新增自动截屏能力，将演示内容截图直接写入会议记录文档，以补充文字记录缺失的图表、演示等视觉信息。管理员可在 Admin console 配置为始终允许截图或仅在录制开启时允许；演示者开始演示时会收到 Gemini 可能截屏的通知，且用户可从 notes 面板关闭该功能。

**阅读价值：**帮助会议组织者与参与者了解会议记录中视觉内容如何被截取，便于管理员预先配置截图权限，以及演示者知晓并关闭截图选项。

**证据与限制：**功能于 2026 年 8 月 3 日起在 Rapid Release 和 Scheduled Release 域逐步推出（最长 15 天可见），仅限 Business Standard/Plus、Enterprise Standard/Plus 及 Google AI Pro for Education 等版本；截图效果与覆盖场景以官方 Help Center 为准。

[原文](https://workspaceupdates.googleblog.com/2026/08/visual-screenshots-now-included-in-Google-Meet-meeting-notes.html)
