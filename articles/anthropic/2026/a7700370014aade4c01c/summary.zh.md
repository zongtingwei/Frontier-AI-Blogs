---
article_id: a7700370014aade4c01c
source_content_hash: d17b23eea9c76b9a0e59f901de3043d68557c9388921a94cfb4e547da3788249
generated_at: '2026-12-17T05:38:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d17b23eea9c76b9a0e59
source_anchor: living artifacts current, and what to save from ephemeral ones
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:38:33+00:00'
  source_content_hash: d17b23eea9c76b9a0e59f901de3043d68557c9388921a94cfb4e547da3788249
  reading_scope: full_text
---

# Claude Code 团队如何使用 Artifacts：临时与长期两类工具

博客介绍 Claude Code 团队将 Artifacts 分为两类：临时性（ephemeral）服务于单个短时场景，如评审简报、会议白板、假设检验时间线，用后即弃；长期性（living）如项目跟踪器和常设仪表盘，需指定负责人，并通过定时任务、连接器拉取实时数据保持更新。文中给出区分方法——问“这个 artifact 会保持有效多久”，并建议弃置临时 artifact 前保留提示词或版式以便复用，例如团队把设计决策清单格式保存为可重跑的 skill。

**阅读价值：**可借鉴该分类方法决定团队内哪些 Claude 生成物需要维护，并按文中入门示例提示词（如指定连接器和显示刷新时间）快速创建日常使用的跟踪器或仪表盘。

**证据与限制：**文中截图仅为示意，不含真实数据；部分功能（如 Claude Meetings 白板、scheduled tasks）当时处于测试或预览阶段，且多数功能仅限付费计划的 Claude Code 与网页/桌面端 Claude 应用。

[原文](https://claude.com/resources/articles/how-the-claude-code-team-uses-artifacts)
