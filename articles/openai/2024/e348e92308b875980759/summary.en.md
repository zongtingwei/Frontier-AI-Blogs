---
article_id: e348e92308b875980759
source_content_hash: 6fbdefce97ec371400d5e31bf45e81381f6a7f2dbf54fe108047b5de71738c6c
source_summary_hash: 20ff5bbca0ff3f0077cf24aa9bb6729ec9e975fcfdae6b7370c0fc761a05bfb6
generated_at: '2026-12-18T01:58:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: all existing API developers with a history of successful payments can
  access the GPT‑4 API with 8K context
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:36+00:00'
  input_hash: 1dbfc1ad75eb0761e24fd5334829d1533fd0f78fb9a6638ef7c088b6f78b0b97
---

# GPT-4 API general availability and deprecation of older models in the Completions API

OpenAI announced GPT-4 API access for all existing API developers with a history of successful payments, offering 8K context, with plans to open it to new developers by the end of the month. It also laid out a deprecation plan for older Completions API models: starting January 4, 2024, base models such as ada, babbage, curie, and davinci will automatically upgrade to babbage-002 or davinci-002; models like text-davinci-003 must be manually switched to gpt-3.5-turbo-instruct; old embeddings models must migrate to text-embedding-ada-002, and Edits API users must migrate to GPT-3.5 Turbo. The post notes the Chat Completions API already accounts for 97% of API GPT usage, and future product improvements will focus on that interface.

## Practical use

Helps API developers understand the GPT-4 access requirements at the time, the 8K context limit, and the mapping from old models to replacements with migration deadlines, useful for planning upgrades or model substitutions.

## Evidence and limitations

Content reflects the product status and plans at publication time; the official note that the ChatGPT API name was retired on April 24, 2024, and now refers to the GPT-3.5 Turbo API applies. Deprecation dates and replacement models are per the original announcement and do not represent current availability.

[Source](https://openai.com/index/gpt-4-api-general-availability)
