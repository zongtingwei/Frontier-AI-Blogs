# Claude Code 使用指南：HTML 相比 Markdown 的优势

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-20

Claude Code 团队成员 Thariq Shihipar 分享其个人经验：用 HTML 替代 Markdown 作为 agent 输出格式。理由包括 HTML 可表达表格、CSS、SVG 图表、交互元素等更丰富的信息，便于视觉化组织长文档，且浏览器可直接渲染便于分享。文章给出探索方案、代码审查、设计原型、信息综合报告和一次性编辑工具五类用例及示例提示词，并提到可用『make an HTML file』这类简单提示即可触发。

### 用途

了解在 Claude Code 工作流中将 HTML 作为输出格式的具体做法与示例提示词，可直接套用其五个用例模板来生成方案探索页、PR 审查页、交互式原型或一次性数据编辑工具。

### 证据与限制

作者自述为个人观点，属于经验分享而非系统评测；文中关于可读性和阅读率提升的说法为个人观察，未提供量化数据；提到的 Opus 4.7 上下文窗口等表述基于博客发布时的情况。

[原文](https://claude.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html)
