---
article_id: 18f931ef096f01e0e4d5
source_content_hash: d8b501b8a72222cba1055ec006b92f04f121368aee59e16b5dd11fc0464d7bb7
generated_at: '2026-11-16T11:34:49+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d8b501b8a72222cba105
source_anchor: For shared drive folders, you can now apply an expiration date specifically
  to the Viewer role.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:48+00:00'
  source_content_hash: d8b501b8a72222cba1055ec006b92f04f121368aee59e16b5dd11fc0464d7bb7
  reading_scope: full_text
---

# 共享云端硬盘支持在分享窗口设置访问到期时间

博客介绍可直接在分享窗口为共享云端硬盘的文件和文件夹设置访问到期时间，其中文件夹仅支持查看者角色。更新还统一了“我的云端硬盘”的到期行为：临时编辑权限到期后，用户恢复为父文件夹赋予的权限，例如查看者，而非完全失去文件访问权；快速发布和定期发布域分别自2025年11月4日、18日起逐步推出。

**阅读价值：**可为临时协作者安排权限自动到期，减少手动清理，并在审查访问权限时考虑父文件夹继承关系。

**证据与限制：**当时仅网页和 Android 手机可设置到期时间，iOS 不支持。功能默认提供且无管理员开关，适用于公告列明的 Workspace 版本、Google One AI Premium、Google AI Pro 和 Ultra，以及 Gemini Business、Enterprise 附加服务；后两者已于2025年1月15日停售。权限到期不一定意味着完全失去访问权。

[原文](https://workspaceupdates.googleblog.com/2025/11/set-sharing-expirations-files-and-folders.html)
