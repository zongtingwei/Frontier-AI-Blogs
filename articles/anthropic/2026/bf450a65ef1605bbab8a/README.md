# Claude Tag 支持在频道中使用个人连接器

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-24

博客介绍 Claude Tag 新增个人连接器支持：在 Slack 频道中发起请求时，Claude 可使用用户自己账号已连接的工具（如个人日历、Drive、CRM），而不再局限于管理员挂载到频道的共享连接器。用户可选择逐条审阅后再发布，或使用 auto 模式自动发布（敏感内容仍需审阅），Enterprise 管理员可强制全员审阅。操作记录仍归属用户个人账号，频道自身工作继续走频道服务账号。

### 用途

说明该功能的适用场景与边界：适合受监督的协作场景（如对照个人文档检查已合并的 PR），而无人值守任务和频道级操作仍需共享连接器；帮助团队规划连接器治理策略（代理身份、仅个人连接器或逐工具配置）。

### 证据与限制

博客为产品功能公告，未提供评测数据；个人连接器不支持无人值守运行，Team 计划先行推出，Enterprise 后续跟进，具体可用性以官方文档为准。

[原文](https://claude.com/resources/articles/claude-tag-now-supports-personal-connectors-in-channels)
