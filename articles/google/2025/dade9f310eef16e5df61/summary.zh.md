---
article_id: dade9f310eef16e5df61
source_content_hash: ed3e81c789ef46a15628efa175d41bdef2dde66678a33bfe9865ccda3bb29557
generated_at: '2026-11-16T11:38:43+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ed3e81c789ef46a15628
source_anchor: This will not immediately change who has access to those items
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:42+00:00'
  source_content_hash: ed3e81c789ef46a15628efa175d41bdef2dde66678a33bfe9865ccda3bb29557
  reading_scope: full_text
---

# Google Drive 正式推出受限访问文件夹并预告权限继承调整

博客宣布共享云端硬盘和“我的云端硬盘”的受限访问文件夹正式推出，使同一目录内可容纳不同访问范围的内容；无权打开者仍可能看到文件夹名称。文中预告到2026年统一限制访问方式，逐步停止“仅更新此项”的做法，并为共享范围窄于父文件夹的既有项目启用受限访问，转换时不立即改变访问者，但之后父级共享变更不再传递给这些项目。

**阅读价值：**可用于梳理文件夹权限继承、修订敏感资料的组织方式，并检查 Drive API 应用是否依赖旧有访问行为。

**证据与限制：**这些是当时的发布与迁移计划，不能据此确认已完成。共享盘管理员及“我的云端硬盘”所有者始终可访问相应受限文件夹；限制访问不隐藏其名称。原文另预告2026年2月强制采用 API 新行为，并于2025年8月调整“编辑者可更改权限和共享”：关闭该设置仍阻止直接分享，但父级权限变更可传递；既有关闭项计划加上受限访问，2025年8月后关闭的项目则不自动添加。

[原文](https://workspaceupdates.googleblog.com/2025/02/updating-access-experience-in-google-drive.html)
