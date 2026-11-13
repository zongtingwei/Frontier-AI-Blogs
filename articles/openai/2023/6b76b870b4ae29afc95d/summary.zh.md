---
article_id: 6b76b870b4ae29afc95d
source_content_hash: 37aae43fdebdf204375f98fc9e5acf391e103bed05b8ba7b646b603bf43d5d2f
generated_at: '2026-11-13T07:43:33+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 602f2f90591708
source_anchor: This is a new way to more reliably connect GPT's capabilities with
  external tools and APIs.
validation: schema, Chinese text, exact source anchor, source version
---

# 函数调用及其他 API 更新

文章介绍当时 Chat Completions API 的函数调用能力：开发者描述函数后，模型可选择输出包含调用参数的 JSON，用于连接外部工具、转换自然语言请求或提取结构化信息。更新还包括 GPT‑4 与 GPT‑3.5 Turbo 新版本、16K 上下文，以及嵌入模型和输入 token 降价。后续补充说明延长了部分旧版本支持期，并强调固定版本与任务评估对迁移的重要性。

**阅读价值：**有助于理解工具调用的基本分工：模型生成参数，应用负责执行，并通过版本比较评估实际任务表现。

**证据与限制：**型号、价格和支持期限均为历史信息；模型升级可能导致部分任务退步，工具输出中的不可信内容也可能诱导非预期操作。

[原文](https://openai.com/index/function-calling-and-other-api-updates)
