# AI 原生软件开发生命周期实践手册

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-21

文章提出以 AI 重构规划、设计、构建、测试、部署和维护六个阶段，通过版本控制中的意图、规格、计划及代码记录连接流程，让人员集中审查关键决策。实践包括用 CLAUDE.md 和 skills 保存团队规范，以 hooks、测试、持续评估和分支保护落实控制，并将生产异常接回开发循环。核心建议是在自动化交接和执行的同时，保留人工审批、权限隔离及可追溯记录。

### 用途

为工程团队逐阶段改造流程提供实施模板，可参考其产物交接、验证闭环、职责分离和事故回归评估设计。

### 证据与限制

内容是官方团队经验与操作建议，未提供对照研究证明整体效率或安全收益；skills 属于建议性控制，自动化效果依赖实际配置、测试质量及人工审查能力。

[原文](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
