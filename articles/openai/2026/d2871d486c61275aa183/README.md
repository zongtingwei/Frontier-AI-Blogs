# V7 Go 用 GPT-5.6 Luna 降低文档处理成本并提升准确率

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-21

博客介绍 V7 Go 平台用 Context Graph 连接企业文档中的实体、关系和引用证据，供 AI 代理直接查询，替代每次请求的重复检索。V7 报告 GPT-5.6 Luna 使每份文档成本比 GPT-5.4 mini 降低 78%、准确率提升 11.6 个百分点，GPT-6 Astra 在其最难的图查询测试（very-hard 级）达到 89%，GPT-5.6 Sol 为 78%。客户案例包括资产管理者筛选交易从一天缩至 15 分钟、理赔处理错误率较人工基线降低 13.5%。

### 用途

了解如何用结构化图记忆（Context Graph）替代长上下文检索以降低成本、提升复杂多步工作流的准确性，以及通过 MCP 在 ChatGPT 和 Codex 中接入企业上下文查询的具体做法。

### 证据与限制

各项数据均为 V7 或客户自报结果，部分在 V7 自建基准（如 HERB、图查询测试）上测得，非独立第三方验证；效率与成本对比基于 V7 所用模型版本间的测试，不代表通用场景表现。

[原文](https://openai.com/index/v7)
