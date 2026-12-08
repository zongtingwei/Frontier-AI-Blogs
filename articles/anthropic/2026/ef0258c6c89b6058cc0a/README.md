# Anthropic 前置部署工程师的企业级 AI Agent 落地流程手册

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-07

Anthropic 前置部署工程（FDE）团队分享将单个 agent 从想法推进到生产的五阶段、13 步方法：用例优先级筛选、发现与设计（含 ARD 文档、架构与平台设计、验收标准）、构建评估与生产影子模式验证、上线签核、以及持续运维与渐进减负。博客指出企业中构建原型只需数天，主要时间消耗在环境访问、专家评审时间、安全合规签核等 agent 本身之外的工作，建议第一天就并行启动这些事项。文章还强调验收标准应在设计期书面约定并锁定，避免上线前门槛反复移动。

### 用途

为企业技术团队提供一套可复用的 agent 落地流程：包括判断用例是否适合 agent 的检查清单、用生产数据快照构建 eval 的规则、基于 Claude Code 的 hillclimbing 迭代步骤、以及上线后指定负责人持续测量和同步 SOP 的做法。

### 证据与限制

内容为 Anthropic 基于自身客户部署经验的最佳实践总结，属方法论参考；文中未给出具体量化效果数据，落地时长与结果因行业、监管环境和组织准备度而异。

[原文](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents)
