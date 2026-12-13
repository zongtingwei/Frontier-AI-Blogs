---
article_id: cba45323be0d5ea13804
source_content_hash: a570ccfad6297e41d334dca50118322332948b84c6edeb54f2e2e7a2a6173d5c
generated_at: '2026-12-13T12:34:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a570ccfad6297e41d334
source_anchor: We removed over 80% of Claude Code's system prompt for more advanced
  models. How to apply the lessons
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:25+00:00'
  source_content_hash: a570ccfad6297e41d334dca50118322332948b84c6edeb54f2e2e7a2a6173d5c
  reading_scope: full_text
---

# Claude 5 系列模型的上下文工程新规则

博客介绍 Anthropic 针对 Claude Opus 5 和 Claude Fable 5 等新一代模型，将 Claude Code 系统提示精简超过 80% 且在内部编码评测中无可测损失。核心经验包括：删除过度约束的旧规则（如禁写注释）、不再给工具使用示例、改用工具描述承载指令、通过渐进式披露把验证与代码审查拆成 skill、用代码和 HTML artifact 等作为更高质量的参考资料。文章还给出 CLAUDE.md 轻量化、skill 按需分文件、用 /doctor 精简上下文等建议。

**阅读价值：**可直接用于优化 Claude Code 的 CLAUDE.md、skills 与系统提示写法：删除过时约束、精简重复指令、采用渐进式披露结构，并用 /doctor 命令自动检查精简效果；对自建 agent harness 的上下文组装也有参考价值。

**证据与限制：**结论基于 Anthropic 自报的内部编码评测和 Claude Code 使用经验，适用于博客介绍的 Claude 5 世代模型，对旧模型或非编码场景未必成立；80% 精简的具体评测指标未在文中列出。

[原文](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
