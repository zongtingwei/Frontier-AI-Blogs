# Introducing the Agents API

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-10

OpenAI released a public beta of its Agents API, letting developers create agents in a single API call by specifying the task, model, tools, and environment, with the harness and infrastructure hosted by OpenAI and shared with Codex. Runtime environments can be an OpenAI-hosted sandbox, self-built infrastructure, or partner sandboxes from Blaxel, Cloudflare, E2B, Modal, and Vercel. Built-in features include automatic context compaction, tool search that loads tool definitions on demand, programmatic tool calling (supporting parallel and chained calls), and parallel collaboration among multiple subagents, with the harness provided by the open-source Codex codebase.

## Practical use

Useful for developers running long-lived agents in the cloud: they can configure CPU/GPU/memory, VPC deployment, file and secret storage without building orchestration and context management themselves, inspect the harness's core logic in the public Codex GitHub repository, and get started via a quickstart.

## Evidence and limitations

The API was in public beta at publication; OpenAI says it will iterate based on feedback before general availability. There is no extra API fee during beta, but tokens and tool usage are billed per the pricing page, and claimed performance gains (such as reduced token usage) are official statements without third-party benchmarks.

[Source](https://openai.com/index/introducing-the-agents-api)
