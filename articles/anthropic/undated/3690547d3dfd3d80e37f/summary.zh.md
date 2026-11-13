---
article_id: 3690547d3dfd3d80e37f
source_content_hash: c97d84d07e3721570a301fcd74b5ad02c13cb340dd4c8617b7b7e8e487eafb50
generated_at: '2026-11-13T08:13:31+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2bde439f15dc26
source_anchor: That agent plans a solution, implements the code change, and creates
  a pull request.
validation: schema, Chinese text, exact source anchor, source version
---

# Sentry 如何借助 Claude Managed Agents 构建端到端缺陷修复

文章介绍 Sentry 将 Seer 的根因分析接入 Claude Managed Agents：先结合源码、错误、日志和指标形成诊断，再由编码代理规划修改、实现代码并创建 PR，交给开发者审查测试。企业称托管运行时承担了沙箱与生命周期管理，使一名工程师在数周内完成初始集成，并减少持续维护自建代理基础设施的负担。

**阅读价值：**为监控平台扩展自动修复提供架构参考：将诊断上下文明确交接给编码代理，同时保留开发者对修改的审查、测试和合并环节。

**证据与限制：**集成速度和运维收益属于企业自报，未给出修复正确率、实际合并率或对照实验。创建可审查 PR 不等于缺陷已解决；原有 Vertex AI 的数据驻留说明不能直接覆盖新增托管流程。

[原文](https://claude.com/customers/sentry)
