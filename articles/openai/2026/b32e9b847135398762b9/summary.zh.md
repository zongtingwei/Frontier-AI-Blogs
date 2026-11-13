---
article_id: b32e9b847135398762b9
source_content_hash: b44dbc6e7637c022f33987a709e6c65180176e5d4df8c11b54d29de012728a3d
generated_at: '2026-11-13T06:32:15+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a3ffb437e93195
source_anchor: 'OpenAI hosts and maintains the harness. You choose the agent’s compute
  environment:'
validation: schema, Chinese text, exact source anchor, source version
---

# 推出 Agents API

文章介绍当时进入公开测试的 Agents API，将支撑 Codex 的代理运行框架和基础设施提供给开发者，用于执行长时间任务。OpenAI 托管维护运行框架，计算环境可选择官方沙箱、自有设施或合作方；功能包括上下文自动压缩、按需工具搜索、程序化工具调用和并行子代理。官方沙箱支持代码、文件及产物处理，并可配置软件包、技能和插件。

**阅读价值：**为开发者评估托管代理架构提供参考，重点涉及运行框架维护、计算环境选择、长任务上下文管理和工具编排的职责划分。

**证据与限制：**文章属于公开测试阶段的产品介绍，没有提供长时间运行可靠性或性能收益的独立数据；当时所谓无额外 API 费用仍需支付所用 token 和工具费用。

[原文](https://openai.com/index/introducing-the-agents-api)
