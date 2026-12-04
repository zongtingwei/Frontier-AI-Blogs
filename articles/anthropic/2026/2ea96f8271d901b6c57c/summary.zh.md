---
article_id: 2ea96f8271d901b6c57c
source_content_hash: 07d8e46ca76c4a0b125c05a3ae441569f02dabf0948992b8467e83b6f9440800
generated_at: '2026-12-04T12:16:30+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 07d8e46ca76c4a0b125c
source_anchor: can now use your own connectors, like your calendar, your drive
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:30+00:00'
  source_content_hash: 07d8e46ca76c4a0b125c05a3ae441569f02dabf0948992b8467e83b6f9440800
  reading_scope: full_text
---

# Claude Tag 在频道中支持个人连接器

博客介绍，Claude Tag（beta）可在 Slack 频道处理请求时调用请求者自己的日历、云盘或 CRM 账户连接器，其他人不能使用。首次需要连接器时会询问请求者，随后在线程中使用；该功能当时先在 Team 计划推出，Enterprise 随后跟进。

**阅读价值：**可让频道任务利用请求者个人的工作数据，并按团队选择的回复审查方式控制发布。

**证据与限制：**可逐条审核后发布，或由自动模式发布并扣留敏感内容检查标记的回复供审核。Claude 发布的内容对频道所有人可见，定时例程仍使用管理员附加到频道的连接器。

[原文](https://claude.com/changelog/claude-tag-personal-connectors)
