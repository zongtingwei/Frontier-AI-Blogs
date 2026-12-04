# Claude Tag 支持 Slack Connect 频道

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-14

博客介绍，Owner 或 Claude Tag 管理员当时可允许 Claude 在与其他组织共享的 Slack Connect 频道中回答，该功能默认关闭；频道转为 Slack Connect 后，原有访问包继续生效。连接器操作需要批准时，Claude 会在线程中发送仅本人可见的 Allow once / Deny 卡片，其他人只看到正在等待；Slack 提供语音片段转写时，Claude 也会读取。

### 用途

便于跨组织频道按需启用 Claude，同时保留访问控制，并以私密审批卡处理连接器操作。

### 证据与限制

Slack Connect 支持默认关闭，需 Owner 或管理员开启；语音内容读取依赖 Slack 已提供转写，原文未说明无转写时的处理方式。

[原文](https://claude.com/changelog/claude-tag-slack-connect)
