---
article_id: 8ed919e30449a8b4ee4e
source_content_hash: 681de8bf7a12bd7712cdffedcbcc3b4defe9cac75d120c78961bef0b686edaca
generated_at: '2026-11-16T12:44:49+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 681de8bf7a12bd7712cd
source_anchor: The new scope grants app access to read and download files from a user’s
  drive that were created or edited by Google Meet
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:48+00:00'
  source_content_hash: 681de8bf7a12bd7712cdffedcbcc3b4defe9cac75d120c78961bef0b686edaca
  reading_scope: full_text
---

# 用于 Google Meet 文件的 Drive API 新 OAuth 权限范围

Google Drive API 新增 drive.meet.readonly OAuth scope，允许应用读取和下载用户 Drive 中由 Google Meet 创建或编辑的文件，包括会议文字记录、笔记和录制内容等。该细粒度权限旨在避免授予过宽的 Drive 访问范围，使应用只获得所需文件的访问权。

**阅读价值：**开发者可用它为会议归档、文字记录或录制文件处理应用配置更具体的授权；管理员和开发者可据此调整 OAuth 同意屏幕及 API scope。

**证据与限制：**权限范围覆盖的是由 Google Meet 创建或编辑的文件，原文没有说它只覆盖 Meet 新建文件，也没有说明应用可访问其他 Drive 文件。功能可见性采用扩展 rollout，可能超过 15 天。

[原文](https://workspaceupdates.googleblog.com/2024/07/access-google-meet-artificats-with-new-drive-api-oauth-scope.html)
