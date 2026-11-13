# Claude Tag 的智能体身份与团队访问模型

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-24

文章介绍 Claude Tag 的 agent identity：共享频道中的 Claude 使用管理员配置的独立账号，权限由工作区基线及频道配置决定，而非沿用请求者个人权限。私有频道拥有独立身份，公开频道共享工作区身份；频道成员可能通过 Claude 访问自己无直接权限的资源。文章还说明凭据注入、网络白名单与审计机制，私信则使用个人账号，即时授权和用户权限叠加检查属于后续计划。

### 用途

有助于管理员理解频道成员资格与智能体资源权限之间的关系，据此设置访问范围、隔离敏感频道并审阅操作日志。

### 证据与限制

属于官方架构说明，未提供独立安全验证；频道权限不等于请求者权限，当时规划中的用户级叠加检查不能当作现有保护。

[原文](https://claude.com/resources/articles/agent-identity-access-model)
