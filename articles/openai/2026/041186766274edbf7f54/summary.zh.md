---
article_id: 041186766274edbf7f54
source_content_hash: a9776d73a431b4133a25bb1c1d509a0b9860728c14cab5d5b1dfe27166d3aafb
generated_at: '2026-11-13T06:46:47+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2c3afa6b2a15ca
source_anchor: In the primary suite, rule-guided variants recovered 98% of the required
  custom findings
validation: schema, Chinese text, exact source anchor, source version
---

# 为 Codex 代码审查配置自定义规则

文章介绍通过 AGENTS.md 为 Codex Code Review 提供按目录限定的审查规则，将兼容性约束、数据边界等团队经验转为可引用的审查依据。官方报告，在包含已知违规与安全反例的主要评测中，规则引导版本找回了 98% 的必需自定义发现，基线为 58.3%。作者建议规则写清必须保持的约束与安全替代方案，并用违规、安全及无关改动检验效果。

**阅读价值：**适合把反复出现的人工审查意见整理为少量、具体的仓库规则，并明确哪些检查应继续由 CI 执行。

**证据与限制：**结果来自官方特定评测，不能直接代表所有仓库的准确率或误报率；规则过宽可能增加噪声，代码审查仍需测试、分支保护和人工审批配合。

[原文](https://developers.openai.com/blog/custom-code-review-rules-for-codex)
