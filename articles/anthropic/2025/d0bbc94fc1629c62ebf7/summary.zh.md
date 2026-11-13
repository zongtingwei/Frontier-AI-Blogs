---
article_id: d0bbc94fc1629c62ebf7
source_content_hash: 524a57997face438fdc86dbf6f38b0801300faeee79f8aabef60d78e9cc000a9
generated_at: '2026-11-13T07:22:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: dc6ea522bac052
source_anchor: combining the memory tool with context editing improved performance
  by 39% over baseline.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 开发者平台的上下文管理

文章介绍当时公开测试的上下文编辑与记忆工具：前者在接近 token 限制时清理陈旧工具调用及结果，后者通过开发者基础设施上的文件保存跨会话信息。两者配合 Claude Sonnet 4.5 的上下文感知，用于保留项目状态、研究发现和中间结果。官方内部智能体搜索评测报告，联合使用性能提升 39%，仅用上下文编辑提升 29%；另一项百轮网页搜索评测中 token 消耗减少 84%。

**阅读价值：**帮助开发者区分窗口内清理与窗口外持久化，设计长任务的状态保存、结果淘汰和客户端存储职责。

**证据与限制：**提升数字来自官方特定评测，正文未详述性能指标定义、样本规模或基线配置；不能直接外推到所有长任务，也不构成永不丢失信息的保证。

[原文](https://claude.com/resources/articles/context-management)
