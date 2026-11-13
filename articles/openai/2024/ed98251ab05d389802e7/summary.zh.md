---
article_id: ed98251ab05d389802e7
source_content_hash: 2a6981128dca4f1da610981e28c5fd8e30150c567c1fd075a6aaa716892679f0
generated_at: '2026-11-13T07:38:19+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 31896840c801d0
source_anchor: In order to force valid outputs, we constrain our models to only tokens
validation: schema, Chinese text, exact source anchor, source version
---

# 在 API 中推出结构化输出

文章介绍 Structured Outputs，通过函数调用或响应格式传入 JSON Schema，结合模型训练与基于上下文无关文法的约束解码，使输出符合指定结构。官方报告，gpt-4o-2024-08-06 在其复杂结构遵循评测中达到 100%，并介绍了 Python、Node SDK 对类型转换和响应解析的支持。该机制适用于信息提取、工具调用和界面生成，但结构合规不代表内容正确。

**阅读价值：**帮助开发者理解结构化输出与普通 JSON 模式的区别，并据此设计类型化接口、校验流程及拒绝或截断响应的处理逻辑。

**证据与限制：**100% 指官方特定评测中的结构符合率；仅支持部分 JSON Schema，新结构首次处理有额外延迟，拒绝、生成中断和并行函数调用仍需单独处理。

[原文](https://openai.com/index/introducing-structured-outputs-in-the-api)
