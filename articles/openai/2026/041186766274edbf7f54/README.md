# 为 Codex 代码审查配置自定义规则

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-20

文章介绍通过 AGENTS.md 为 Codex Code Review 提供按目录限定的审查规则，将兼容性约束、数据边界等团队经验转为可引用的审查依据。官方报告，在包含已知违规与安全反例的主要评测中，规则引导版本找回了 98% 的必需自定义发现，基线为 58.3%。作者建议规则写清必须保持的约束与安全替代方案，并用违规、安全及无关改动检验效果。

### 用途

适合把反复出现的人工审查意见整理为少量、具体的仓库规则，并明确哪些检查应继续由 CI 执行。

### 证据与限制

结果来自官方特定评测，不能直接代表所有仓库的准确率或误报率；规则过宽可能增加噪声，代码审查仍需测试、分支保护和人工审批配合。

[原文](https://developers.openai.com/blog/custom-code-review-rules-for-codex)
