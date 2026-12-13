# Claude Tag 的 agent identity 访问模型介绍

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-24

博客介绍 Claude Tag 面向多人协作场景的 agent identity 访问模型：管理员在工作区层面为 Claude 定义独立身份，按频道继承权限，可在频道级别覆盖连接器、仓库访问、技能与常设指令等配置。私有频道各有独立身份，公开频道共享工作区身份，记忆与访问遵守边界；DM 则使用用户个人 claude.ai 账户凭据。安全方面凭据独立存储、网络出口白名单，所有例行任务、记忆写入和网络调用均记录审计。

### 用途

帮助管理员理解如何把权限从按用户改为按频道划分，以及如何从基线配置起步、依据审计记录逐步扩展 Claude 的工具访问范围。

### 证据与限制

内容为官方产品介绍与内部使用经验分享，权限模型细节和后续功能（如 just-in-time 凭据授予）属于当时规划，具体可用性以官方文档为准。

[原文](https://claude.com/resources/articles/agent-identity-access-model)
