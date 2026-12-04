---
article_id: 0d77275fad17816f4a4c
source_content_hash: 98df9d396855a97896c909ad7cd7edfc2bc4f314fb90ae39a818a74c55bde9e5
generated_at: '2026-12-04T12:16:47+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 98df9d396855a97896c9
source_anchor: Every skill that loads takes up room in the conversation, so this shows
  you which to remove
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:47+00:00'
  source_content_hash: 98df9d396855a97896c909ad7cd7edfc2bc4f314fb90ae39a818a74c55bde9e5
  reading_scope: full_text
---

# /skill-doctor 显示 Claude Code 技能的上下文成本

博客介绍，当时 Claude Code 的 `/skill-doctor` 会列出已加载但未使用的技能，以及每项技能占用的上下文成本。由于每个加载的技能都会占用对话空间，该命令可帮助用户明确应移除哪些技能，而不必自行猜测。

**阅读价值：**适合排查加载技能造成的上下文占用，并据此清理未使用技能、腾出对话空间。

**证据与限制：**博客只说明未使用情况和上下文成本，未提供节省量评测，也未表示未使用技能在所有后续任务中都应删除。

[原文](https://claude.com/changelog/claude-code-skill-doctor)
