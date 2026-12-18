# OpenAI API 更新：Function calling、新模型版本与降价

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-06-13

博客介绍 Chat Completions API 新增 function calling，开发者可用 JSON Schema 描述函数，gpt-4-0613 和 gpt-3.5-turbo-0613 会判断是否调用函数并输出符合签名的 JSON 参数，用于调用外部工具、自然语言转 API/SQL 调用和从文本提取结构化数据。同时发布 gpt-4-32k-0613 和 gpt-3.5-turbo-16k（上下文约为 20 页文本），并将 gpt-3.5-turbo 输入 token 降价 25% 至每 1K 输入 $0.0015、embeddings 模型 text-embedding-ada-002 降价 75% 至每 1K tokens $0.0001。旧版本 gpt-3.5-turbo-0301、gpt-4-0314、gpt-4-32k-0314 原定 2023 年 9 月 13 日停用，后经反馈延长至至少 2024 年 6 月 13 日。

### 用途

开发者可据此了解 function calling 的三种典型用途（聊天机器人接外部工具、自然语言转 API 调用或 SQL 查询、结构化数据提取）及 functions 和 function_call 参数的用法；也可用于查询当时各模型版本的定价、上下文长度和停用时间线，规划 API 迁移与成本。

### 证据与限制

内容为 2023 年 6 月发布（含 7 月 20 日停用延期更新）的官方公告，价格、模型版本和停用日期仅反映当时情况，不代表当前可用状态。function calling 由模型输出 JSON，实际函数执行由开发者完成；博客也指出工具输出中的不可信数据可能诱导模型执行非预期操作，建议仅使用可信工具并在有真实影响操作前加用户确认。

[原文](https://openai.com/index/function-calling-and-other-api-updates)
