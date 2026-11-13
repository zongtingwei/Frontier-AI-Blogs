---
article_id: 204b6e144823e80d92b9
source_content_hash: 077c1770b826c64d9c217e7dffe58f12507d3c9190d7cb957542e634cc790288
source_summary_hash: 1790ea891704b5585aa485a5339df3dfc15421fca2e6aa585a5d5fc0e2517af7
generated_at: '2026-11-13T10:49:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: o3 and o4-mini can now call tools and functions directly within their
  chain-of-thought in the Responses API
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:01+00:00'
  input_hash: be799a93f01bad7a60df4f11ed39d4e5268f5b266fab02e13ab52256618d0d17
---

# New tools and features in the Responses API

The article covers new Responses API features at the time: remote MCP support, image generation, Code Interpreter, enhanced file search, plus background execution, reasoning summaries, and encrypted reasoning items. o3 and o4-mini can call tools during reasoning and retain reasoning tokens between requests and tool calls to improve multi-step task handling. It also describes multi-vector-store search, streaming image previews and multi-turn editing, model support differences, and tool billing.

## Practical use

Offers interface design reference for building long-running, multi-tool agents, especially for evaluating asynchronous execution, cross-request reasoning reuse, and enterprise data retention needs.

## Evidence and limitations

Tool support varies by model—at the time only o3 supported image generation among the reasoning models; encrypted reasoning items require zero-data-retention-eligible customers, and performance/cost improvements are not fully quantified in the text.

[Source](https://openai.com/index/new-tools-and-features-in-the-responses-api)
