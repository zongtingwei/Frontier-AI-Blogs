---
article_id: f9f61bb291c6103ba55c
source_content_hash: b044b032fbb258c28ecc9ef5c940e0efade8a1eea7af08bafe40b80005ecc75d
generated_at: '2026-12-13T12:35:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b044b032fbb258c28ecc
source_anchor: model performance degrades as context grows because attention gets
  spread
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:29+00:00'
  source_content_hash: b044b032fbb258c28ecc9ef5c940e0efade8a1eea7af08bafe40b80005ecc75d
  reading_scope: full_text
---

# Claude Code 会话管理与 1M 上下文使用指南

博客介绍 Claude Code 中上下文窗口、context rot 与 compaction 的工作原理，并给出五种分支选择：继续、/rewind 回退、/clear 新会话、/compact 压缩和 subagent 子代理。文中给出实用建议，如新任务开新会话、用 rewind 代替纠正式重试、用子代理隔离只产出中间噪声的任务，并提供一张情境与工具对应的决策表。

**阅读价值：**可直接用于优化 Claude Code 日常会话管理：了解何时压缩、何时清空、何时派子代理，减少 context rot 与坏 compact 带来的质量下降，并可用 /usage 命令查看用量。

**证据与限制：**基于 Anthropic 团队在 Claude Code 1M 上下文版本下的使用经验与客户反馈，属于官方实践建议，无量化评测数据；具体效果因任务类型与使用方式而异。

[原文](https://claude.com/resources/articles/using-claude-code-session-management-and-1m-context)
