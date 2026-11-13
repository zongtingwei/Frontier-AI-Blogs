# Responses API 新增工具与功能

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-21

文章介绍 Responses API 当时新增的远程 MCP 支持、图像生成、Code Interpreter 和文件搜索增强，以及后台执行、推理摘要和加密推理项。o3 与 o4-mini 可在推理过程中调用工具，并在请求与工具调用之间保留推理 token，以改善连续任务处理。文章还说明多向量库搜索、图像流式预览与多轮编辑等用途，以及不同模型的支持范围和工具计费。

### 用途

为构建长任务、多工具智能体提供接口设计参考，尤其适合评估异步执行、跨请求推理复用和企业数据保留需求。

### 证据与限制

工具支持存在模型差异，当时推理模型系列中仅 o3 支持图像生成；加密推理项涉及符合零数据保留资格的客户，性能与成本改善未在正文中完整量化验证。

[原文](https://openai.com/index/new-tools-and-features-in-the-responses-api)
