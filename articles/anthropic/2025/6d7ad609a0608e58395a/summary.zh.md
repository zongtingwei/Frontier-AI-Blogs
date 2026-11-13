---
article_id: 6d7ad609a0608e58395a
source_content_hash: d80609f225bd0628a9dd5d89a07f87d097332ea55d1e49975ce66730f9bf3022
generated_at: '2026-11-13T07:22:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: dc6ea522bac052
source_anchor: Context, therefore, must be treated as a finite resource with diminishing
  marginal returns.
validation: schema, Chinese text, exact source anchor, source version
---

# 面向 AI 智能体的有效上下文工程

文章将上下文工程定义为持续选择和维护推理所需信息，覆盖系统提示、工具、外部数据与交互历史，并强调上下文增多可能削弱检索和推理精度。实践建议包括清晰而不过度细化的指令、精简工具、代表性示例，以及利用文件路径等轻量引用按需加载数据。针对长任务，作者比较会话压缩、结构化笔记和子智能体架构，强调按任务特点权衡信息保留、检索速度与上下文隔离。

**阅读价值：**为智能体开发提供上下文预算和故障诊断框架，可用于减少冗余工具结果、设计持久记忆，并选择适合长任务的状态管理方式。

**证据与限制：**主要是工程经验与方法论，未提供各策略在统一任务集上的完整对照；压缩可能丢失关键信息，运行时检索也会增加延迟并依赖工具设计。

[原文](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
