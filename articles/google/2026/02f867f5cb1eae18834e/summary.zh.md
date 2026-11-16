---
article_id: 02f867f5cb1eae18834e
source_content_hash: 736b1054f69bbf3baeed0072ff8182b602a63d1540f0503e99d822d21107b87b
generated_at: '2026-11-16T11:21:33+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 736b1054f69bbf3baeed
source_anchor: These IDs allow developers to identify specific tool calls requested
  by the model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:32+00:00'
  source_content_hash: 736b1054f69bbf3baeed0072ff8182b602a63d1540f0503e99d822d21107b87b
  reading_scope: full_text
---

# Gemini API 更新：工具组合、上下文流转与 Gemini 3 地图接入

博客介绍在单次请求中组合 Google Search、Google Maps 等内置工具与自定义函数，并保留工具调用及响应，使后续调用和对话轮次能够复用上下文。每次调用新增唯一 ID，用于匹配异步或并行执行的响应；Google Maps 接入扩展至 Gemini 3 系列，提供地点、商家和通勤信息。这些功能当时也支持 generateContent API，官方推荐使用具备服务端状态管理和统一推理轨迹的 Interactions API。

**阅读价值：**可参考文中的检索加库存查询示例，设计公共信息检索与内部业务函数衔接的流程，并通过调用 ID 排查并行工具响应的对应关系。

**证据与限制：**文中关于降低延迟、简化编排和提升位置相关回答准确性的描述未附量化评测；代码是功能示例，不能据此确认复杂业务流程的实际可靠性。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tooling-updates)
