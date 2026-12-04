---
article_id: 413f27a5a488469ab257
source_content_hash: b90ba072d2b67286aad62efebeecadc06e7e4c1f75ab1f5d0def9aef8e3dd4e2
generated_at: '2026-12-04T12:16:36+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: b90ba072d2b67286aad6
source_anchor: The agent writes a program that sends many agents out in phases
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:36+00:00'
  source_content_hash: b90ba072d2b67286aad62efebeecadc06e7e4c1f75ab1f5d0def9aef8e3dd4e2
  reading_scope: full_text
---

# Managed Agents 测试版支持动态工作流

博客介绍，Claude Managed Agents 的动态工作流可处理由许多部分组成的任务，例如审阅数百份文档。代理会编写程序，分阶段派出多个代理并合并结果，服务器随后把该程序作为 workflow run 在后台执行。该功能当时在 Claude Platform 以 beta 提供，使用 managed-agents-2026-04-01 请求头，将代理的 multiagent 字段设为 {"type": "multiagent_20261001", "workflows": {"type": "enabled"}} 启用，并通过系统提示说明何时启动；每次运行通过会话事件流中的 workflow_run.* 事件报告。

**阅读价值：**适合把大批量、可拆分任务组织为分阶段的多代理运行，并通过事件流跟踪后台执行与结果汇总。

**证据与限制：**需要指定 beta 请求头、显式启用配置并编写启动条件；博客只说明运行机制，未提供处理质量、成本、速度或可靠性的评测结果。

[原文](https://claude.com/changelog/managed-agents-dynamic-workflows-beta)
