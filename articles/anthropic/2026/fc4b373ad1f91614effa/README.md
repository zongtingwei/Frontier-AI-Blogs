# Claude Code 管理员可屏蔽指定模型

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-25

博客介绍，管理员可通过 `deniedModels` 托管设置在 Claude Code 中屏蔽指定模型，即使 `availableModels` 已允许这些模型也仍会拒绝。若团队要求每个模型使用前均经批准，可将 `availableModelsMatch` 设为 `exact`，使 `availableModels` 条目只允许其明确命名的版本，新版本在列入清单前保持屏蔽。

### 用途

该配置适合实行逐模型或逐版本审批的团队，可形成默认不允许新版本、审批后再开放的模型准入流程。

### 证据与限制

功能范围是 Claude Code 的管理员托管设置；精确匹配要求按明确版本维护清单，博客未说明其他客户端、通配规则或冲突配置的更多细节。

[原文](https://claude.com/changelog/claude-code-denied-models)
