---
article_id: c2ef6c3fee1e227352e9
source_content_hash: dae90a4b15fc5c9160c9a27848eee46b238eb736c00c159be28da40bd991be1d
generated_at: '2026-11-16T11:36:55+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: dae90a4b15fc5c9160c9
source_anchor: Users cannot override the Gemini conversation history settings configured
  by their admin.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:55+00:00'
  source_content_hash: dae90a4b15fc5c9160c9a27848eee46b238eb736c00c159be28da40bd991be1d
  reading_scope: full_text
---

# Gemini 应用对话历史管理设置：预配置、保留期限与发布完成

博客介绍管理员预配置 Gemini 应用对话历史：默认开启并保留18个月，超过期限的活动自动删除；用户不能覆盖管理员设置，此前个人设置也会被覆盖。关闭后新聊天仍在账号中保存最多72小时，用于提供服务和处理反馈，但不显示在活动记录中；原有历史仍按保留期限存储。设置界面自2025年5月5日起发布，5月8日更新预计5月22日开始执行，6月5日更新确认发布完成。

**阅读价值：**可用于制定组织的 Gemini 聊天记录保留配置，明确关闭历史记录与立即删除既有聊天之间的区别。

**证据与限制：**适用于具有 Gemini 应用访问权限的 Workspace 用户，不改变应用服务开关，也不影响 Gmail 等 Workspace 应用中的 Gemini；原文说明无论历史记录开关状态，聊天内容均遵循所述企业隐私与安全保护。

[原文](https://workspaceupdates.googleblog.com/2025/05/pre-configure-the-gemini-app-conversation-history-admin-setting.html)
