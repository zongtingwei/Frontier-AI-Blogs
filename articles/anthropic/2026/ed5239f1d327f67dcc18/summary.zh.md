---
article_id: ed5239f1d327f67dcc18
source_content_hash: 6b202b363f1be8009a7adb9795dbbdfee91b25d48c6b9ebd31f1b0f119a785cd
generated_at: '2026-12-13T12:34:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6b202b363f1be8009a7a
source_anchor: you ask for a change, Claude gathers context, takes action, verifies
  the results
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:32+00:00'
  source_content_hash: 6b202b363f1be8009a7adb9795dbbdfee91b25d48c6b9ebd31f1b0f119a785cd
  reading_scope: full_text
---

# Claude Code 用 skills 搭建验证循环教程

博客介绍如何在 Claude Code 中将人工检查步骤封装为验证循环：先记录重复的手动检查，写成纯英文流程，再用 skill-creator 或手写 SKILL.md 编码为 skill。文中给出 Anthropic 内部使用的四种运行方式——standalone、embedded、chained 和 PR 级别——并列举内置支持（/verify skill、toolchain 报错处理、Code Review 研究预览、GitHub Actions、spec validation、Claude Managed Agents 的 rubrics）。

**阅读价值：**可直接照搬文中的 SKILL.md 示例（如日志卫生检查、组件脚手架加 eslint、safe-refactor 链式封装）和六步流程，把项目特定的确定性检查交给 Claude 自动迭代；文中的模式选择指南帮助判断何时该嵌入、何时该链式或上 PR 门禁。

**证据与限制：**内容基于当时 Claude Code 的功能与 Anthropic 团队实践，部分功能（Code review 研究预览、Managed Agents rubrics）处于预览或 beta 状态；文中提醒链式循环会增加 token 消耗，需先测试再推广，属于经验性建议而非评测数据。

[原文](https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills)
