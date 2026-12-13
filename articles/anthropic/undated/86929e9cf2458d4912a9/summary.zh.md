---
article_id: 86929e9cf2458d4912a9
source_content_hash: 7b1087764fb2a3624dff98ac6a905e063f93f5f583663375bd968bb82a9f96c4
generated_at: '2026-12-13T12:39:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7b1087764fb2a3624dff
source_anchor: 'overall model spend fell 18–19%: roughly $10K saved per day'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:09+00:00'
  source_content_hash: 7b1087764fb2a3624dff98ac6a905e063f93f5f583663375bd968bb82a9f96c4
  reading_scope: full_text
---

# Dust 案例研究：借助 Claude 降低 agent 运行成本并加深自动化深度

Dust 是面向企业的人机协作 AI 平台，允许非工程人员在共享工作区中无代码构建连接公司数据与工具的 agent。官方案例称，Dust 在采用 Claude 后通过三层 prompt 缓存优化，将缓存读取占比从约 30% 提升至 65%，模型总支出下降约 18%（约每天节省 1 万美元），并将每次运行的 tool 调用上限从 4–5 步提升至 8 步以上，执行循环最高支持 24 次 tool 调用；其 Deep Research agent 可跨数据仓库、网络和内部来源运行 10 分钟以上，平台还基于 MCP 同时作为客户端与服务器集成工具。

**阅读价值：**了解企业 AI 平台如何通过 prompt 缓存分层策略降低长时 agent 的 token 成本，以及提升 agent 自主工具调用深度的工程实践（执行循环重构、MCP 集成、子 agent 委派框架），可为企业 agent 架构的成本优化与编排设计提供参考。

**证据与限制：**数据来自 Anthropic 官方客户案例中的企业自报结果，成本节省与使用率（如 70% 周活跃）未经独立验证；Claude Code 带来的 AI 代码占比提升（约 30% 升至 60–90%）为 Dust 内部估计，因工程师而异，不代表一般适用效果。

[原文](https://claude.com/customers/dust)
