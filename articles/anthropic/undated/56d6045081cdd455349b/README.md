# Notion 基于 Claude Managed Agents 部署外部代理的案例分析

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

Anthropic 与 Notion 产品经理 Eric Liu 的问答案例。Notion 在 Claude Managed Agents 上推出 External Agents，三周内用户创建了约 18,000 个 Claude 代理、执行约 140,000 步，90% 的对话轮次是页面、Slack 消息或定时任务触发的自动化而非直接聊天。官方报告还提到 Notion 借助 Managed Agents 的基础设施、沙箱和 GitHub 端点省去自建工作，并用技能市场让代理自动维护技能库，产品还提到通过 prompt caching 降低约 90% 成本。

### 用途

了解企业协作平台如何以 Claude 品牌代理集成第三方模型能力，包括代理权限管理、触发式自动化和人类审批工作流的具体做法，可为设计多代理协作与技能维护机制提供参考。

### 证据与限制

内容来自 Anthropic 官方客户案例问答，属于企业自报数据与经验分享（如 18,000 个代理、90% 成本降幅均由 Notion 方面自述），无独立验证；主要反映发布初期的使用情况，不构成效果保证。

[原文](https://claude.com/customers/notion-qa)
