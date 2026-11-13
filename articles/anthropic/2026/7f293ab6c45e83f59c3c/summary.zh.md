---
article_id: 7f293ab6c45e83f59c3c
source_content_hash: d747eca07ad275ffec9447a316b4ff512e33a7efbd87b788c644735bf250d9e5
generated_at: '2026-11-13T06:54:57+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: bd8475be34aaf2
source_anchor: Skills are folders of instructions, scripts, and resources that agents
  can discover and use
validation: schema, Chinese text, exact source anchor, source version
---

# 构建 Claude Code 的经验：Anthropic 如何使用技能

文章总结 Anthropic 内部使用数百个 Claude Code 技能的经验，将其归纳为工具使用、验证、数据分析、工作流、脚手架、代码审查、部署、排障和运维九类。作者强调技能是包含指令、脚本与资源的文件夹，建议优先记录真实失败点，通过渐进加载、明确触发描述、可复用代码和按需钩子提高实用性，并借助仓库或插件市场分发、使用日志和持续维护改进技能。

**阅读价值：**适合团队设计技能库时参考，尤其有助于明确单个技能的职责、组织参考资料、沉淀易错点及选择分发方式。

**证据与限制：**这些做法来自内部工程经验，文中未给出验证技能改善质量的量化数据或对照实验；分类并非完整标准，相关功能描述仅反映文章当时状态。

[原文](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills)
