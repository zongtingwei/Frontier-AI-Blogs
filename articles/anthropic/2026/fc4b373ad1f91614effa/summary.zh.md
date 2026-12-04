---
article_id: fc4b373ad1f91614effa
source_content_hash: 302f7850124dd473c9b66a8146c7ad6498459aba139f212a7c4843669284c0bd
generated_at: '2026-12-04T12:17:02+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 302f7850124dd473c9b6
source_anchor: If your team approves each model before it's used
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:02+00:00'
  source_content_hash: 302f7850124dd473c9b66a8146c7ad6498459aba139f212a7c4843669284c0bd
  reading_scope: full_text
---

# Claude Code 管理员可屏蔽指定模型

博客介绍，管理员可通过 `deniedModels` 托管设置在 Claude Code 中屏蔽指定模型，即使 `availableModels` 已允许这些模型也仍会拒绝。若团队要求每个模型使用前均经批准，可将 `availableModelsMatch` 设为 `exact`，使 `availableModels` 条目只允许其明确命名的版本，新版本在列入清单前保持屏蔽。

**阅读价值：**该配置适合实行逐模型或逐版本审批的团队，可形成默认不允许新版本、审批后再开放的模型准入流程。

**证据与限制：**功能范围是 Claude Code 的管理员托管设置；精确匹配要求按明确版本维护清单，博客未说明其他客户端、通配规则或冲突配置的更多细节。

[原文](https://claude.com/changelog/claude-code-denied-models)
