# Claude Sonnet 5.5 使用指南：适用场景、价格与迁移要点

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-28

博客介绍 Claude Sonnet 5.5 为 Claude 5.5 家族第二款模型，称比 Sonnet 5 更聪明且快 30%，单 token 价格不变，因每任务 token 用量更低多数工作最多可省 30% 成本。指南给出模型选择表、定价（输入 $2/百万 token、输出 $10/百万 token）、1M 上下文等技术参数，并梳理从 Sonnet 5 迁移的五项破坏性变更和一项响应结构变更，包括 thinking 默认开启需用 between_tools 关闭、tool_choice 限制、computer use 工具集替换等。

### 用途

开发者在选型、定价预算和从 Sonnet 5 迁移时可参照此指南：按任务类型选择 Sonnet 5.5 或 Opus 5.5，按 agentic、延迟敏感等场景调整 effort 档位，并用给出的代码示例处理 thinking 与工具调用的破坏性变更。

### 证据与限制

内容为官方博客自述，性能与成本收益（如快 30%、最多省 30%）为厂商报告，含 Epic Games 引述亦属企业早期测试自报，实际效果需以用户自身评测为准；部分功能（如 display updates、per-message effort）为 beta，模型 ID 与参数以各平台文档为准。

[原文](https://claude.dev/blog/building-with-claude-sonnet-5-5)
