---
article_id: 35364b1503f2b0aadfe6
source_content_hash: 1fa26a26b5eeb6507bb8e42d27e58fd6a7953e755132bc0008409a5ea82a882e
generated_at: '2026-12-04T12:16:43+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 1fa26a26b5eeb6507bb8
source_anchor: claude plugin eval runs a plugin's eval suite against Claude Code and
  returns scored, reproducible results
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:42+00:00'
  source_content_hash: 1fa26a26b5eeb6507bb8e42d27e58fd6a7953e755132bc0008409a5ea82a882e
  reading_scope: full_text
---

# claude plugin eval 可评估插件变更效果

博客介绍，`claude plugin eval` 当时可针对 Claude Code 运行插件的 eval 测试套件，返回带评分、可复现的 JSON 结果和 HTML 报告。开发者因此能在发布变更前判断插件是变好还是变差；具体选项可通过 `claude plugin eval --help` 查看。

**阅读价值：**适合把插件修改前后的评测结果纳入发布检查，并用结构化结果和报告进行复跑与比较。

**证据与限制：**结论依赖插件自身的 eval 套件；博客未说明评分标准，也不能据此推断所有真实使用场景的质量。

[原文](https://claude.com/changelog/claude-plugin-eval)
