---
article_id: a76463269fe24214350f
source_content_hash: 57ca825361a3b86df4b90fd25191fc6b770efa2be67ed3eefdc553fba4606833
generated_at: '2026-11-13T07:01:55+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b99b6095cb1a4f
source_anchor: Each became an interface that made few assumptions about the others,
  and each could fail or be replaced independently.
validation: schema, Chinese text, exact source anchor, source version
---

# 扩展 Managed Agents：将推理与执行解耦

文章解释 Managed Agents 如何把模型及运行框架、执行沙箱和持久会话日志拆成独立组件，使沙箱与框架可分别恢复，并将凭据隔离在生成代码可访问的环境之外。会话日志保存在上下文窗口之外，支持按事件片段重新读取；沙箱按需启动也减少了等待，官方报告首个 token 延迟的中位数下降约 60%、第 95 百分位下降超过 90%，同时支持多框架与多执行环境扩展。

**阅读价值：**为长任务智能体的故障恢复、凭据隔离、可恢复上下文和按需资源调度提供架构设计参考。

**证据与限制：**延迟改善是官方内部架构结果，未给出完整负载、样本和测量条件；持久日志保障可重新读取，不代表模型会自动选对上下文或任务必然成功。

[原文](https://www.anthropic.com/research/managed-agents)
