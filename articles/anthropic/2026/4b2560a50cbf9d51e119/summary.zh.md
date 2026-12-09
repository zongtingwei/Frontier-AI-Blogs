---
article_id: 4b2560a50cbf9d51e119
source_content_hash: 31518f33fe770e81397d58ccbf130c96f415d7c17158b30b19037b10b7497dde
generated_at: '2026-12-09T00:48:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 31518f33fe770e81397d
source_anchor: Claude reads every top-level message in the group DM and may reply
  without a mention.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:48:48+00:00'
  source_content_hash: 31518f33fe770e81397d58ccbf130c96f415d7c17158b30b19037b10b7497dde
  reading_scope: full_text
---

# Claude Tag 功能扩展至 Slack 群组私聊

博客介绍 Claude Tag 现已支持 Slack 群组私聊（group DM）：创建群聊时把 Claude 加入为成员，然后提及 @Claude 即可发起请求。Claude 会读取群聊中所有顶层消息，可能无需被提及就会回复。该功能产生的费用计入组织而非个人席位，Claude Tag 目前在 Team 和 Enterprise 计划中处于 beta 阶段。

**阅读价值：**帮助 Team 和 Enterprise 用户在不创建独立频道的情况下，让少数成员在群组私聊中共享并使用 Claude 处理任务；具体访问与设置可查阅官方文档。

**证据与限制：**Claude Tag 仍为 beta 功能，仅限 Team 和 Enterprise 计划；群组私聊中 Claude 可能不经提及即回复，费用计入组织账户。

[原文](https://claude.com/changelog/claude-tag-group-dms)
