---
article_id: d6cfbbaee6ce130d849c
source_content_hash: 7f055ee62d9b207b8a627a07a871c0291a3ea7c0e0eee5284547c633e904d0c9
generated_at: '2026-12-04T12:15:51+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 7f055ee62d9b207b8a62
source_anchor: through the Claude API, without changing your session's effort setting
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:50+00:00'
  source_content_hash: 7f055ee62d9b207b8a627a07a871c0291a3ea7c0e0eee5284547c633e904d0c9
  reading_scope: full_text
---

# 输入 ultrathink 可将单轮提升至 xhigh 强度

博客当时介绍，在终端输入 `ultrathink`，可通过 Claude API 将 Claude Opus 5.5、Sonnet 5.5、Haiku 5.5 和 Fable 5.1 的当前一轮提升至 `xhigh` 强度，不改变会话设置；在 Claude 工作时输入，则提升该轮剩余部分。该功能要求 Claude Code 2.1.311 或更高版本。该词仅在可提升强度时显示彩虹色，被引用、属于文件路径或受较低强度上限限制时不可用；在 Amazon Bedrock 等不支持的提供商上应直接设置强度级别。

**阅读价值：**适合临时提高某一轮任务的处理强度，同时保留原会话配置，并可根据颜色判断命令是否生效。

**证据与限制：**仅适用于原文列出的模型、Claude API 和指定版本，部分提供商不支持；原文未比较输出质量、速度或成本。

[原文](https://claude.com/changelog/claude-code-ultrathink)
