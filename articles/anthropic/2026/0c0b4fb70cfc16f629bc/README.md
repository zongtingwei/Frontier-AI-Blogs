# Claude Duet 的安全、隐私与信息安全保护

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-23

文章介绍研究预览阶段的 Claude Duet 如何为持续运行、跨账户代办任务设置保护：重要操作须审批，独立分类器核查行动意图和外发敏感信息，部分操作即使获批仍被禁止。密码、令牌和浏览器与模型隔离，用户可查看任务、管理连接及重置记忆；断开应用不会自动清除已记住的信息，官方也承认敏感信息检测仍会漏报或误报。

### 用途

适合评估个人代理的授权边界、凭据隔离和隐私管理，也可为设计审批流程及断连后的数据清理机制提供参考。

### 证据与限制

属于官方架构与测试说明，未提供攻击成功率或误报率等量化结果；部分测试仍在进行，1Password 登录当时只是后续计划。

[原文](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)
