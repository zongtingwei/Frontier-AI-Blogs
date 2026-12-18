---
article_id: 6b76b870b4ae29afc95d
source_content_hash: c9eddabe9b0d249dcf5d5084a7ffbe158b0be91683e9e92435baf79f07e2bc3e
source_summary_hash: fa14704fb7426db9a2e0a4d1cbe11a02fbda3b017f64589e7e86c6aa401cd1e7
generated_at: '2026-12-18T01:59:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Developers can now describe functions to `gpt-4-0613` and `gpt-3.5-turbo-0613`,
  and have the model intelligently choose to output
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:36+00:00'
  input_hash: 0af0fa3f5a2860f44ae5a7a7f75e241d5a9c4dd1b28fe38173ecc8590c79dd73
---

# Function calling and other API updates

OpenAI's blog announces function calling in the Chat Completions API, where developers describe functions with JSON Schema and gpt-4-0613 and gpt-3.5-turbo-0613 decide whether to call them and output JSON arguments matching the signature. It also introduces gpt-4-32k-0613 and gpt-3.5-turbo-16k (context of roughly 20 pages of text), cuts gpt-3.5-turbo input token pricing by 25% to $0.0015 per 1K input tokens and text-embedding-ada-002 by 75% to $0.0001 per 1K tokens. The older gpt-3.5-turbo-0301, gpt-4-0314, and gpt-4-32k-0314 models were originally set to shut down on September 13, 2023, later extended to at least June 13, 2024.

## Practical use

Developers can learn the three typical uses of function calling (chatbots with external tools, natural language to API/SQL calls, structured data extraction) and the functions and function_call parameters, and use the post to check pricing, context lengths, and deprecation timelines for planning API migration and costs.

## Evidence and limitations

This is an official announcement from June 2023 (with a July 20 update on the deprecation extension), so prices, model versions, and dates reflect that period only, not current availability. The model only outputs JSON while developers execute functions; the post warns that untrusted data in tool output can induce unintended model actions and recommends trusted tools plus user confirmation for operations with real-world effects.

[Source](https://openai.com/index/function-calling-and-other-api-updates)
