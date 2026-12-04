---
article_id: be09b19c3e97baafce76
source_content_hash: d32b7c2dea0460f2dd5311aff0c36633a543abff68be4886fafe1df43ebf9774
generated_at: '2026-12-04T12:16:35+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: d32b7c2dea0460f2dd53
source_anchor: After about 54 minutes idle, a conversation of 200K tokens or more
  gets compacted
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:35+00:00'
  source_content_hash: d32b7c2dea0460f2dd5311aff0c36633a543abff68be4886fafe1df43ebf9774
  reading_scope: full_text
---

# Claude Code 自动压缩空闲长对话

博客当时介绍，终端中的长对话空闲约 54 分钟后，若达到至少 200K tokens，Claude Code 会在一小时提示缓存到期前自动压缩，使下一条消息不必重新处理全部内容。界面会显示以“Compacted while idle”开头的一行。用户可用 CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS 调整 200K-token 最低门槛，或在 settings.json 中设置 "idleCompaction": false 关闭；两种配置均要求 Claude Code 2.1.290 或更高版本。

**阅读价值：**用户可利用该机制减少长时间离开后恢复长会话时的重复处理，并按项目需要调整压缩门槛或禁用自动行为。

**证据与限制：**自动压缩针对达到 token 门槛且满足空闲条件的会话；配置能力受 2.1.290 或更高版本限制，博客未给出压缩后信息完整性或实际成本变化的数据。

[原文](https://claude.com/changelog/claude-code-idle-compaction)
