# Claude 官方提示工程最佳实践指南

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-10

Claude 团队整理的提示工程指南，介绍核心技巧：明确指令、提供上下文与动机、具体化要求、使用示例（one-shot/few-shot）、允许模型表达不确定性。进阶技巧包括预填充响应、思维链提示、输出格式控制和多提示链式拆解，并说明 XML 标签与角色提示等早期技术对现代模型已非必需。

### 用途

可直接按其中的示例模板改写自己的提示词；决策框架表可帮助按任务类型（格式控制、推理、多阶段任务）选择合适技巧；故障排查清单用于诊断输出过泛、格式不一致、幻觉等常见问题。

### 证据与限制

内容为官方经验性建议而非对照实验结论，效果因任务与模型版本而异；文中提及 Claude 4.x、Claude 5 等产品特性及 extended thinking 功能，属于博客当时的介绍，具体可用性需以官方文档为准。

[原文](https://claude.com/resources/articles/best-practices-for-prompt-engineering)
