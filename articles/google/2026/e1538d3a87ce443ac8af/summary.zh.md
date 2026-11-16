---
article_id: e1538d3a87ce443ac8af
source_content_hash: 6f5a0bdc4cbda1a2058e60bbf3675a4ab9c9f4b4a9b0c56006c4ac4d295edddb
generated_at: '2026-11-16T11:10:10+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6f5a0bdc4cbda1a2058e
source_anchor: automatically upload these files to a new folder in the host's My Drive
  called
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:10:10+00:00'
  source_content_hash: 6f5a0bdc4cbda1a2058e60bbf3675a4ab9c9f4b4a9b0c56006c4ac4d295edddb
  reading_scope: full_text
---

# Google Meet 会议笔记、转录和录像自动整理至 Google Drive

博客介绍 Google Meet 改进会议文件在 Google Drive 中的组织方式：会后自动将笔记、转录和录像上传到主持人 My Drive 中新建的“Google Meet”文件夹，并按会议分入子文件夹（同一周期会议的各次实例共用一个文件夹）；有权限的参会者也会在其“Google Meet”文件夹中看到源文件的快捷方式。此前这些文件仅上传到主持人的 My Drive 且不按会议组织。

**阅读价值：**用户和团队成员可更方便地按会议查找笔记、转录和录像，不再依赖收件箱或手动整理；管理员可借此规划文档结构。

**证据与限制：**功能适用于所有 Google Workspace 客户；旧“Meet Recordings”文件夹将被自动更名为“Legacy Meet Recordings”并移入新文件夹结构，管理员应审计依赖特定文件夹名称或 ID 的 API 脚本和自动化流程；过渡期间用户可能短暂看到两个文件夹并存。

[原文](https://workspaceupdates.googleblog.com/2026/07/google-meet-now-organizes-your-meeting-notes-transcripts-and-recordings-in-your-Google-Drive.html)
