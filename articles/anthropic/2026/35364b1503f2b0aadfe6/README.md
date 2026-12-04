# claude plugin eval 可评估插件变更效果

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-11

博客介绍，`claude plugin eval` 当时可针对 Claude Code 运行插件的 eval 测试套件，返回带评分、可复现的 JSON 结果和 HTML 报告。开发者因此能在发布变更前判断插件是变好还是变差；具体选项可通过 `claude plugin eval --help` 查看。

### 用途

适合把插件修改前后的评测结果纳入发布检查，并用结构化结果和报告进行复跑与比较。

### 证据与限制

结论依赖插件自身的 eval 套件；博客未说明评分标准，也不能据此推断所有真实使用场景的质量。

[原文](https://claude.com/changelog/claude-plugin-eval)
