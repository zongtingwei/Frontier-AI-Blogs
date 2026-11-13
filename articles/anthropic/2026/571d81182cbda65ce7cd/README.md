# Claude Code 引入多智能体代码审查

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-09

文章介绍 Claude Code 的 Code Review：多个智能体并行查找缺陷、复核误报并按严重程度排序，最终在 PR 中提交汇总和行内评论，合并批准仍由人决定。官方报告，内部获得实质审查评论的 PR 比例由16%升至54%，平均审查约20分钟、费用通常为15至25美元。正文发布时面向 Team 和 Enterprise 开放研究预览，页首另附已正式可用的更新提示。

### 用途

为团队评估深度自动代码审查提供流程、时间和成本参考，也展示了按仓库启用、组织预算上限和分析面板等管理方式。

### 证据与限制

效果数据来自官方内部测试与早期客户案例；低于1%的发现被标记错误，不等于经独立测量的真实误报率，也未说明漏报率，产品状态需按正文与更新分别理解。

[原文](https://claude.com/resources/articles/code-review)
