# Access Transparency 提供人员访问记录

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-11

博客介绍，每当 Anthropic 人员读取客户保留的 Messages API 或 Claude Code 内容时，Access Transparency 会向 Compliance API Activity Feed 添加 `anthropic_access` 事件，记录时间、所属部门和原因。事件在两个工作日内到达，只覆盖人员访问，不覆盖自动化处理；当时面向 Claude API 和 AWS 上 Claude Platform 的符合条件客户，可由 Anthropic 客户代表协助提出设置请求。

### 用途

可用于审计 Anthropic 人员对保留内容的人工访问，并按部门、时间和原因核查事件。

### 证据与限制

仅覆盖保留内容的人工读取，事件可能延迟至两个工作日，不记录自动化处理，且仅限符合条件客户并需客户代表设置。

[原文](https://claude.com/changelog/access-transparency)
