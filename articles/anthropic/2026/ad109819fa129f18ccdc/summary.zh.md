---
article_id: ad109819fa129f18ccdc
source_content_hash: e1b9423e54906b29bbb7b44e09df0ae2e2c64b834ccdc10013dac2cf3c8c2592
generated_at: '2026-11-13T07:02:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: e07aa2bc168dae
source_anchor: Auto mode may have a small impact on token consumption, cost, and latency
  for tool calls.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Code 自动模式：减少长任务中的权限审批中断

文章介绍 Claude Code 自动模式，由分类器检查潜在破坏、敏感数据外传或恶意代码执行风险，让被判定安全的操作自动继续，并在阻止风险操作后引导模型尝试其他路径。持续触发阻止时，系统最终会请求用户审批。正文记录当时面向 Team 的研究预览及后续开放计划，页首另以 2026 年 7 月 10 日更新说明已面向所有用户正式开放。

**阅读价值：**帮助开发者和管理员理解该权限模式的用途、启用与禁用入口，以及减少审批中断时需要考虑的调用成本和延迟。

**证据与限制：**正文与页首更新对应不同发布阶段；分类器可能漏放危险操作或误拦良性操作，文章仍建议在隔离环境使用，且未给出量化安全评测。

[原文](https://claude.com/resources/articles/auto-mode)
