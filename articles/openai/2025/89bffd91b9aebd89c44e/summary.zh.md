---
article_id: 89bffd91b9aebd89c44e
source_content_hash: efe4d2f7c1ae87bcdc7bc3b0b353340d6547d173e8048e7e2b218877427463b4
generated_at: '2026-11-13T07:28:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 384e15a485e2cb
source_anchor: We are replacing the existing GPT‑4o‑based model for Operator with
  a version based on OpenAI o3.
validation: schema, Chinese text, exact source anchor, source version
---

# OpenAI o3 与 o4-mini 系统卡补充：o3 Operator

这篇系统卡补充说明，Operator 当时将从基于 GPT‑4o 的模型切换为基于 o3 的版本，而 API 版本继续基于4o。o3 Operator 沿用多层安全设计，并增加针对计算机操作、确认与拒绝边界的安全微调数据；它虽继承 o3 的编程能力，但没有原生代码环境或终端访问权限。

**阅读价值：**帮助读者区分 Operator 产品与 API 的模型版本，并理解浏览器操作能力、安全训练和执行环境权限之间的边界。

**证据与限制：**给定正文只概述版本变化与安全设计，没有提供安全评测数值或实际任务表现；不能据此认定所有计算机操作风险已被解决。

[原文](https://openai.com/index/o3-o4-mini-system-card-addendum-operator-o3)
