# 使用技能在 Claude Code 中构建验证循环

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-22

文章介绍将反复执行的人工检查写成技能，让 Claude Code 在修改后运行检查、修复问题并再次验证，涵盖测试、规范核对及项目特定规则。文中按独立调用、嵌入生成技能、技能串联和每次 PR 执行四种方式解释接入位置，并建议先记录检查流程、在新任务中验证触发效果，再逐步推广为团队共享的质量检查。

### 用途

提供把日志规范、界面验收和 API 兼容性等人工经验转成可重复检查的实施思路，便于选择合适的自动化触发方式。

### 证据与限制

属于实践指南，未给出缺陷检出率或可靠性评测；串联可能增加 token 成本，团队级检查应待流程稳定后推广，内置或插件托管技能不适合直接嵌入修改。

[原文](https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills)
