---
article_id: 8135256ef89c72df6ad5
source_content_hash: 48adf82fca649b5615c7dd811001da47d025fa7e4468d844a323f5a7262177bf
generated_at: '2026-12-04T12:15:50+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 48adf82fca649b5615c7
source_anchor: Leave a conversation of 200K tokens or more idle for about an hour
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:49+00:00'
  source_content_hash: 48adf82fca649b5615c7dd811001da47d025fa7e4468d844a323f5a7262177bf
  reading_scope: full_text
---

# VS Code 与桌面应用支持闲置对话摘要

博客介绍，闲置压缩当时也适用于 VS Code 扩展，以及 Claude Desktop 的 Code 标签页中本机或 SSH 会话。至少 200K token 的对话闲置约一小时后会被摘要；若提示缓存已过期，下一条消息将发送摘要而非完整对话。界面会显示“a summary written while you were away”，可在 settings.json 中将 idleCompaction 设为 false 关闭。

**阅读价值：**处理超长编程会话的用户可理解缓存过期后的上下文变化，并通过明确配置项选择是否启用自动摘要。

**证据与限制：**触发条件包括至少 200K token 和约一小时闲置，摘要替代完整对话还以提示缓存过期为前提；文中只说明上述 VS Code 与 Desktop 场景，未声称所有会话都适用。

[原文](https://claude.com/changelog/idle-compaction-vs-code-and-desktop)
