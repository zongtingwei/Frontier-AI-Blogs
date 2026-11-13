---
article_id: ed5239f1d327f67dcc18
source_content_hash: f696a1f4652b949d43030c17fc41625c778a0cac6082d0376a9ddf84402c230c
generated_at: '2026-11-13T06:45:28+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 8402201b1476ba
source_anchor: A verification loop is a repeating cycle where an AI agent checks its
  own work
validation: schema, Chinese text, exact source anchor, source version
---

# 使用技能在 Claude Code 中构建验证循环

文章介绍将反复执行的人工检查写成技能，让 Claude Code 在修改后运行检查、修复问题并再次验证，涵盖测试、规范核对及项目特定规则。文中按独立调用、嵌入生成技能、技能串联和每次 PR 执行四种方式解释接入位置，并建议先记录检查流程、在新任务中验证触发效果，再逐步推广为团队共享的质量检查。

**阅读价值：**提供把日志规范、界面验收和 API 兼容性等人工经验转成可重复检查的实施思路，便于选择合适的自动化触发方式。

**证据与限制：**属于实践指南，未给出缺陷检出率或可靠性评测；串联可能增加 token 成本，团队级检查应待流程稳定后推广，内置或插件托管技能不适合直接嵌入修改。

[原文](https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills)
