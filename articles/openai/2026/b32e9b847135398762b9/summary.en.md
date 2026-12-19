---
article_id: b32e9b847135398762b9
source_content_hash: 85ec49130c708f22bfde3857bc83545bea73054d823a2dff2a6375f8ef9f2d8a
source_summary_hash: 3ea5e03feaf31b3b9e06f4612ac06d215d00395aeabb3edfee9a9191b531dabe
generated_at: '2026-12-19T06:34:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: create a production-ready agent in a single API call by specifying
  the task, model, tools, and environment
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:36:53+00:00'
  input_hash: 807417381b569b76a0a82a32535c9339b17d0b6ae59d9dc1eee8235b32d5374f
---

# Introducing the Agents API

OpenAI released a public beta of its Agents API, letting developers create agents in a single API call by specifying the task, model, tools, and environment, with the harness and infrastructure hosted by OpenAI and shared with Codex. Runtime environments can be an OpenAI-hosted sandbox, self-built infrastructure, or partner sandboxes from Blaxel, Cloudflare, E2B, Modal, and Vercel. Built-in features include automatic context compaction, tool search that loads tool definitions on demand, programmatic tool calling (supporting parallel and chained calls), and parallel collaboration among multiple subagents, with the harness provided by the open-source Codex codebase.

## Practical use

Useful for developers running long-lived agents in the cloud: they can configure CPU/GPU/memory, VPC deployment, file and secret storage without building orchestration and context management themselves, inspect the harness's core logic in the public Codex GitHub repository, and get started via a quickstart.

## Evidence and limitations

The API was in public beta at publication; OpenAI says it will iterate based on feedback before general availability. There is no extra API fee during beta, but tokens and tool usage are billed per the pricing page, and claimed performance gains (such as reduced token usage) are official statements without third-party benchmarks.

[Source](https://openai.com/index/introducing-the-agents-api)
