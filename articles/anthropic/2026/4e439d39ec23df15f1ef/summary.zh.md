---
article_id: 4e439d39ec23df15f1ef
source_content_hash: 5e0ada333a2c6b71f62ef74d313f2c864f3a40ebac425bd444b104e710bd9d7f
generated_at: '2026-12-23T01:39:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5e0ada333a2c6b71f62e
source_anchor: build a test set from old pull requests that introduced bugs you later
  fixed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:15+00:00'
  source_content_hash: 5e0ada333a2c6b71f62ef74d313f2c864f3a40ebac425bd444b104e710bd9d7f
  reading_scope: full_text
---

# /eval-builder：用历史 PR 调优 Claude Code 代码审查

博客介绍 /eval-builder 命令，可在仓库根目录运行，用于检验 /code-review 对自己代码的效果。它从过去引入 bug 后又修复的旧 pull request 构建测试集，在合并时的代码状态上运行 /code-review，并报告哪些 bug 会被发现。对漏检的 bug 可在 REVIEW.md 中添加审查规则后重新运行评测验证效果。

**阅读价值：**帮助团队用自己历史 bug 检验代码审查效果，并通过添加 REVIEW.md 规则迭代改进审查准确性。

**证据与限制：**/eval-builder 处于 beta 阶段，仅限符合条件的 Claude 订阅使用；构建测试集和运行评测会计入用量。

[原文](https://claude.com/changelog/eval-builder-for-code-review-beta)
