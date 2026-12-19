# The next evolution of the Agents SDK

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-15

OpenAI's official blog introduces the updated Agents SDK, giving developers a model-native harness and native sandboxed execution so agents can inspect files, run commands, edit code, and handle long-running tasks in controlled environments. The harness includes configurable memory, sandbox-aware orchestration, Codex-style filesystem tools, and integrations with MCP, skills, AGENTS.md, shell, and apply_patch primitives. The sandbox supports bring-your-own or built-in options (Blaxel, Cloudflare, Daytona, E2B, Modal, Runloop, Vercel) and uses a Manifest abstraction to mount local files plus AWS S3, Google Cloud Storage, Azure Blob Storage, and Cloudflare R2 data. Separating harness from compute keeps credentials out of the model's code-execution environment, supports snapshots and state restoration, and scales across parallel sandboxes.

## Practical use

Developers can learn the SDK's architecture (harness/sandbox separation), the list of supported sandboxes and storage integrations, and how to set up portable workspaces for agents from prototype to production, to evaluate whether to adopt the SDK for agent infrastructure.

## Evidence and limitations

The new harness and sandbox capabilities launch with Python only; TypeScript support is planned for later, and features like code mode and sub-agents are still in development. Customer quotes are self-reported by testing customers and actual results need developer verification; pricing is per token and per tool use.

[Source](https://openai.com/index/the-next-evolution-of-the-agents-sdk)
