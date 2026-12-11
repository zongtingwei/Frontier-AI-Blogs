---
article_id: d9be924d297218fe94bd
source_content_hash: 2bee2aff1674812730d9b1362d9d7bd0b25834e3bb2fb63658fe2576596164f5
generated_at: '2026-12-11T03:01:25+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 2bee2aff1674812730d9
source_anchor: Local code reviews in Claude Code now follow the severity guidance
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:25+00:00'
  source_content_hash: 2bee2aff1674812730d9b1362d9d7bd0b25834e3bb2fb63658fe2576596164f5
  reading_scope: full_text
---

# Claude Code 本地代码审查支持遵循 REVIEW.md

博客介绍，Claude Code 的本地代码审查当时可读取仓库默认分支根目录的 REVIEW.md，遵循团队设定的严重性指导、跳过路径和额外检查。团队可在 Claude Code 中运行 /code-review，按自身关注点开展审查。

**阅读价值：**便于团队将既有审查规范直接用于本地代码检查，减少审查标准与项目要求不一致的情况。

**证据与限制：**当时适用于所有包含 Claude Code 的套餐，但需要 Claude Code 2.1.333 或更高版本。

[原文](https://claude.com/changelog/code-review-follows-review-md)
