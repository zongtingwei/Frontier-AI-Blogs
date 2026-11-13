# Block 如何用 Claude Fable 编排数千个拉取请求

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-08

访谈介绍 Block 使用 Claude Fable 5 规划跨仓库的大规模代码迁移，再指挥较小模型完成文件修改和测试，并通过 Buzz 协作工作区观察进展。团队按模型及推理强度组合评测效率，同时将主分支合并和生产部署留给人类，部署要求双人批准，并结合网络允许列表、独立安全检查及模型防护控制风险。

### 用途

为大型代码迁移提供分层编排参考：把高层设计与执行任务分配给不同模型，并将成本选择、可见性和发布权限一并纳入系统设计。

### 证据与限制

材料为企业负责人访谈，规模和质量判断未附受控对照或完整指标；测试中拒绝绕过审批不等于普遍安全保证，按需生成客户产品的描述包含未来设想。

[原文](https://claude.com/resources/articles/how-block-orchestrates-claude-fable-across-thousands-of-pull-requests)
