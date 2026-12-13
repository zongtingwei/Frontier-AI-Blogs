---
article_id: bf450a65ef1605bbab8a
source_content_hash: 63ad51a56525b19438466710f55bc66335242d8ce873021c5f248496cd3775b0
generated_at: '2026-12-13T12:34:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 63ad51a56525b1943846
source_anchor: Claude Tag can now use your connectors for requests you make in a channel.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:06+00:00'
  source_content_hash: 63ad51a56525b19438466710f55bc66335242d8ce873021c5f248496cd3775b0
  reading_scope: full_text
---

# Claude Tag 支持在频道中使用个人连接器

博客介绍 Claude Tag 新增个人连接器支持：在 Slack 频道中发起请求时，Claude 可使用用户自己账号已连接的工具（如个人日历、Drive、CRM），而不再局限于管理员挂载到频道的共享连接器。用户可选择逐条审阅后再发布，或使用 auto 模式自动发布（敏感内容仍需审阅），Enterprise 管理员可强制全员审阅。操作记录仍归属用户个人账号，频道自身工作继续走频道服务账号。

**阅读价值：**说明该功能的适用场景与边界：适合受监督的协作场景（如对照个人文档检查已合并的 PR），而无人值守任务和频道级操作仍需共享连接器；帮助团队规划连接器治理策略（代理身份、仅个人连接器或逐工具配置）。

**证据与限制：**博客为产品功能公告，未提供评测数据；个人连接器不支持无人值守运行，Team 计划先行推出，Enterprise 后续跟进，具体可用性以官方文档为准。

[原文](https://claude.com/resources/articles/claude-tag-now-supports-personal-connectors-in-channels)
