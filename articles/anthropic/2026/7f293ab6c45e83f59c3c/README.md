# 构建 Claude Code 的经验：Anthropic 如何使用技能

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-03

文章总结 Anthropic 内部使用数百个 Claude Code 技能的经验，将其归纳为工具使用、验证、数据分析、工作流、脚手架、代码审查、部署、排障和运维九类。作者强调技能是包含指令、脚本与资源的文件夹，建议优先记录真实失败点，通过渐进加载、明确触发描述、可复用代码和按需钩子提高实用性，并借助仓库或插件市场分发、使用日志和持续维护改进技能。

### 用途

适合团队设计技能库时参考，尤其有助于明确单个技能的职责、组织参考资料、沉淀易错点及选择分发方式。

### 证据与限制

这些做法来自内部工程经验，文中未给出验证技能改善质量的量化数据或对照实验；分类并非完整标准，相关功能描述仅反映文章当时状态。

[原文](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills)
