---
article_id: d0bdb0a44331be9cadef
source_content_hash: 52ae926c9b5436b8e82a3ed4a8a27bc6ef5da533a8b24d8cf914a988e4a58763
generated_at: '2026-12-13T12:34:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 52ae926c9b5436b8e82a
source_anchor: we define loops as agents repeating cycles of work until a stop condition
  is met
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:51+00:00'
  source_content_hash: 52ae926c9b5436b8e82a3ed4a8a27bc6ef5da533a8b24d8cf914a988e4a58763
  reading_scope: full_text
---

# Claude Code 循环工程入门：从回合式到主动式循环

Claude Code 团队将循环定义为代理重复执行工作直到满足停止条件，并按触发方式分为四类：回合式（用户提示触发）、目标式（/goal，用确定性退出条件如 Lighthouse 分数控制）、定时式（/loop 与 /schedule，处理周期性任务）和主动式（事件驱动、无人在场，可组合 auto mode 与 dynamic workflows）。文章还给出用 skills 编码验证步骤、用第二个代理做代码审查的质量管理方法，以及用 /usage、限定间隔、脚本化确定性工作等控制 token 用量的建议。

**阅读价值：**为使用 Claude Code 的开发者提供选择循环类型的对照表和上手路径，可用于设计验证型 SKILL.md、设置 /goal 停止条件、规划定时任务，以及在扩大运行前用小规模试点控制成本。

**证据与限制：**内容基于 Claude Code 团队当时的工具与功能说明，dynamic workflows 和 /schedule 标注为研究预览，实际可用性以官方文档为准；文章属于工程实践指南，无独立评测数据支持其效果。

[原文](https://claude.com/resources/articles/getting-started-with-loops)
