# Claude Code 自动压缩空闲长对话

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-14

博客当时介绍，终端中的长对话空闲约 54 分钟后，若达到至少 200K tokens，Claude Code 会在一小时提示缓存到期前自动压缩，使下一条消息不必重新处理全部内容。界面会显示以“Compacted while idle”开头的一行。用户可用 CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS 调整 200K-token 最低门槛，或在 settings.json 中设置 "idleCompaction": false 关闭；两种配置均要求 Claude Code 2.1.290 或更高版本。

### 用途

用户可利用该机制减少长时间离开后恢复长会话时的重复处理，并按项目需要调整压缩门槛或禁用自动行为。

### 证据与限制

自动压缩针对达到 token 门槛且满足空闲条件的会话；配置能力受 2.1.290 或更高版本限制，博客未给出压缩后信息完整性或实际成本变化的数据。

[原文](https://claude.com/changelog/claude-code-idle-compaction)
