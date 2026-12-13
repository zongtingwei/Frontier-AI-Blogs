# Opus 5.5 使用指南：在 Claude 与 Claude Code 中提示、长任务与结果检查

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-22

博客介绍如何在 Claude 应用和 Claude Code 中使用 Opus 5.5：用一条消息交代完整任务并定义完成标准，删除“think carefully”类提示（模型每次回复前会自行思考），长任务运行中可随时输入补充指令。还建议在 CLAUDE.md 中写明何时停下询问、将审计等大任务拆给并行 subagents、把任务清单存为文件，以及在人工审查前让模型先审 diff。

### 用途

可作为 Opus 5.5 的实操提示手册，直接套用其中的示例提示词完成代码迁移、代码审计、diff 审查、图像理解和长对话加速等任务；附有安全拦截后的切换模型操作步骤和长任务前检查清单。

### 证据与限制

内容为官方使用建议，部分结论（如回复更快启动、长编码任务可运行数小时、低 effort 比 Opus 5 更少误报）来自厂商自报测试与早期用户反馈，非独立评测；fast mode 为研究预览且按 token 计费更高；bio/cyber 安全拦截可能误标正常工作。

[原文](https://claude.dev/blog/getting-the-most-out-of-opus-5-5)
