---
article_id: c77d5c8f4314732c4b21
source_content_hash: a87369d20d6d4f9d2c537d0c05daf2bd9e0e75c383eae7fa9a60fcbcd7673d0f
generated_at: '2026-12-15T03:51:58+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: a87369d20d6d4f9d2c53
source_anchor: If you're an admin of Claude Desktop on a third-party cloud and use
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:51:58+00:00'
  source_content_hash: a87369d20d6d4f9d2c537d0c05daf2bd9e0e75c383eae7fa9a60fcbcd7673d0f
  reading_scope: full_text
---

# Suspend session deletion 设置停止生效及迁移要求

第三方云上的 Claude Desktop 管理员若使用 Suspend session deletion（sessionRetentionHold），须在 2026 年 12 月 17 日中午 12 点（PT）前行动，否则其保留的闲置会话将被永久删除；4.16336.0 及之后版本忽略该设置并采用保留期限。聊天连同文件、Cowork 任务连同上传与输出、Code 会话连同对话会被删除，但所选文件夹中的未提交工作、项目和 memory 保留。

**阅读价值：**要保留这些会话，应先在设置相关期限的配置及每个设置其中任一期限的分组策略中，将 chatSessionRetentionDays、coworkSessionRetentionDays、codeSessionRetentionDays 均设为 3,650 天；设备获得新期限后，再移除 sessionRetentionHold。

**证据与限制：**期限过后删除不可恢复，应用不会向用户显示警告；步骤要求按顺序修改所有相关配置和分组策略，不能先移除 sessionRetentionHold。

[原文](https://claude.com/changelog/suspend-session-deletion-ends-december-17)
