# Claude Sonnet 5.6 思考功能常开及 API 迁移说明

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-21

官方变更日志说明 Claude Sonnet 5.6 无法关闭 Thinking，相比 Sonnet 5.5 属破坏性变更。将 thinking.type 设为 between_tools 的请求会返回 400 错误，应用需在切换到 Sonnet 5.6 前改为 adaptive，由 Claude 自行决定推理量。思考按输出 token 计费，可通过 output_config.effort 设置更低 effort 级别以减少用量。

### 用途

帮助使用 between_tools 设置的开发者在迁移到 Sonnet 5.6 前识别破坏性变更并调整 API 参数，避免请求报错；同时了解按 effort 级别控制思考 token 消耗的成本控制方法。

### 证据与限制

内容为该版本变更日志的信息，仅涉及 Sonnet 5.6 的思考行为与迁移要求；effort 级别与 adaptive 模式的实际效果未在文中给出量化数据。

[原文](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)
