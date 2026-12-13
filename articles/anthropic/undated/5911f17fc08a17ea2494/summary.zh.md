---
article_id: 5911f17fc08a17ea2494
source_content_hash: 55171b959652b9235b5c54af03386487ebc21f3cd48bafa51ea668241fbf61fd
generated_at: '2026-12-13T12:39:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 55171b959652b9235b5c
source_anchor: I always imagined skills as a kind of mutable knowledge
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:22+00:00'
  source_content_hash: 55171b959652b9235b5c54af03386487ebc21f3cd48bafa51ea668241fbf61fd
  reading_scope: full_text
---

# Vercel 访谈：基于开放 Skills 标准构建技能生态与 skills.sh 注册表

Vercel 软件负责人 Andrew Qu 介绍了其为 Claude Code 和 Claude Desktop 开发的 Deploy to Vercel 技能，可将 Claude 中的成果一键部署并获得可分享链接。他还讲述了内部首个技能（React 最佳实践技能）的由来，以及其数据科学代理 d0 依赖约 100 个技能来编码聚合、指标和时间序列等场景。访谈还涉及技能选择机制（依赖描述性标题，并称 Opus 4.8 匹配意图效果好）、skills.sh 注册表设计、与 MCP 和记忆的互补关系，以及非开发者作者贡献热门技能的现象。

**阅读价值：**帮助团队理解如何在内部用技能沉淀迁移、调试、设计系统等流程经验，以及如何通过描述性命名让代理正确匹配技能；对想为 Claude 编写或安装自定义技能的开发者提供选型与起步思路。

**证据与限制：**内容为 Vercel 一方的访谈自述，内部效率提升等说法属个案经验而非系统评测；技能安装方式、skills.sh 功能与 eve 框架均以博客介绍为准，属当时状态，不代表长期可用。

[原文](https://claude.com/customers/vercel-qa)
