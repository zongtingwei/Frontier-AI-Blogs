# /eval-builder：用历史 PR 调优 Claude Code 代码审查

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-14

博客介绍 /eval-builder 命令，可在仓库根目录运行，用于检验 /code-review 对自己代码的效果。它从过去引入 bug 后又修复的旧 pull request 构建测试集，在合并时的代码状态上运行 /code-review，并报告哪些 bug 会被发现。对漏检的 bug 可在 REVIEW.md 中添加审查规则后重新运行评测验证效果。

### 用途

帮助团队用自己历史 bug 检验代码审查效果，并通过添加 REVIEW.md 规则迭代改进审查准确性。

### 证据与限制

/eval-builder 处于 beta 阶段，仅限符合条件的 Claude 订阅使用；构建测试集和运行评测会计入用量。

[原文](https://claude.com/changelog/eval-builder-for-code-review-beta)
