# Claude Code 近期质量问题的调查与修复复盘

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-23

Anthropic 将部分用户报告的质量下降归因于三项产品层变更：默认推理强度降低、闲置会话恢复后持续误删历史推理，以及压缩回复长度的系统提示。官方称这些问题涉及 Claude Code、Agent SDK 和 Cowork，API 本身未受影响，并已于4月20日全部修复；后续措施包括扩大公开版本内部使用、加强逐模型评测与提示审计，以及分阶段发布。

### 用途

为排查代理质量退化提供具体线索：同时检查推理配置、上下文保留和系统提示，并覆盖闲置恢复等长会话场景。

### 证据与限制

这是官方事故复盘，未提供完整独立复现实验；提示变更导致的3%下降来自其中一项评测，不能解读为所有任务均下降同样幅度。

[原文](https://www.anthropic.com/research/april-23-postmortem)
