---
article_id: a1a78d02b65af983f1c8
source_content_hash: 26bad0cee45e4b858ceba178c090df23798f98aadf253ec4a39e1db530c922c3
generated_at: '2026-11-16T12:54:02+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 26bad0cee45e4b858ceb
source_anchor: when users upload files that have the same filename as an existing
  file, they’ll be deduplicated
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:02+00:00'
  source_content_hash: 26bad0cee45e4b858ceba178c090df23798f98aadf253ec4a39e1db530c922c3
  reading_scope: full_text
---

# Google Drive 上传同名文件时改进去重

Google Drive 改进了从 Drive 下载文件、在本地修改后重新上传的处理方式。上传与现有文件同名的文件时，系统会进行去重，并将旧文件保存在修订历史中；同名文件夹也会合并。若用户希望保留独立副本，可在上传后点击“Keep as separate file”。博客称该功能当时已向网页 Rapid release 用户提供。

**阅读价值：**适合反复上传更新版本的文件，减少重复文件并保留回退到旧版本的路径。

**证据与限制：**去重依据是文件名，博客没有说明同名但内容不同的全部判定规则；发布状态和可用范围属于当时的说明。

[原文](https://workspaceupdates.googleblog.com/2016/09/improving-deduplication-flow-when.html)
