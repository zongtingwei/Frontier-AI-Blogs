# Gemini API 更新：工具组合、上下文流转与 Gemini 3 地图接入

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-17

博客介绍在单次请求中组合 Google Search、Google Maps 等内置工具与自定义函数，并保留工具调用及响应，使后续调用和对话轮次能够复用上下文。每次调用新增唯一 ID，用于匹配异步或并行执行的响应；Google Maps 接入扩展至 Gemini 3 系列，提供地点、商家和通勤信息。这些功能当时也支持 generateContent API，官方推荐使用具备服务端状态管理和统一推理轨迹的 Interactions API。

### 用途

可参考文中的检索加库存查询示例，设计公共信息检索与内部业务函数衔接的流程，并通过调用 ID 排查并行工具响应的对应关系。

### 证据与限制

文中关于降低延迟、简化编排和提升位置相关回答准确性的描述未附量化评测；代码是功能示例，不能据此确认复杂业务流程的实际可靠性。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tooling-updates)
