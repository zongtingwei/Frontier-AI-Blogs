# 在 API 中推出结构化输出

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-08-06

文章介绍 Structured Outputs，通过函数调用或响应格式传入 JSON Schema，结合模型训练与基于上下文无关文法的约束解码，使输出符合指定结构。官方报告，gpt-4o-2024-08-06 在其复杂结构遵循评测中达到 100%，并介绍了 Python、Node SDK 对类型转换和响应解析的支持。该机制适用于信息提取、工具调用和界面生成，但结构合规不代表内容正确。

### 用途

帮助开发者理解结构化输出与普通 JSON 模式的区别，并据此设计类型化接口、校验流程及拒绝或截断响应的处理逻辑。

### 证据与限制

100% 指官方特定评测中的结构符合率；仅支持部分 JSON Schema，新结构首次处理有额外延迟，拒绝、生成中断和并行函数调用仍需单独处理。

[原文](https://openai.com/index/introducing-structured-outputs-in-the-api)
