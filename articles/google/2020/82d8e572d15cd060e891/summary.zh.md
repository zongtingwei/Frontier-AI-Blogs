---
article_id: 82d8e572d15cd060e891
source_content_hash: 60ad881648d73de77afd4e5469f6887711196452cede83d87749fc6b03ddd9eb
generated_at: '2026-11-16T12:53:41+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 60ad881648d73de77afd
source_anchor: Access checker will run and may suggest permission changes for multiple
  Drive video and audio files
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:41+00:00'
  source_content_hash: 60ad881648d73de77afd4e5469f6887711196452cede83d87749fc6b03ddd9eb
  reading_scope: full_text
---

# Slides 的 Access checker 在共享给新用户时检查权限

博客介绍 Google Slides 的 Access checker 功能更新：继此前在插入 Drive 中存储的音视频文件时检查权限后，此次扩展为在将演示文稿共享给其他用户或群组后也执行检查——关闭共享对话框时运行，可能对多个已嵌入的 Drive 音视频文件建议权限更改。功能默认开启。

**阅读价值：**帮助演示者和编辑者确认所有查看者都能正常播放嵌入的音视频，无需手动逐个调整权限。

**证据与限制：**仅针对嵌入 Drive 音视频内容的权限建议；管理员可通过 Help Center 文档管理该功能的组织级设置。

[原文](https://workspaceupdates.googleblog.com/2020/10/improved-access-checker-slides-sharing.html)
