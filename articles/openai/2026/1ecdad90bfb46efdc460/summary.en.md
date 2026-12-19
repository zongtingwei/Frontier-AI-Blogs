---
article_id: 1ecdad90bfb46efdc460
source_content_hash: 1c38e6e1f98a79f74c1d433af8ecd1547622b82c53efb65c3f55ddba19a7558d
source_summary_hash: 750dfa08d8f0cfb481c696f5dcd40e66459dd5afd43b375cdfb076e62d777c1b
generated_at: '2026-12-19T06:35:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a model-native harness that lets agents work across files and tools
  on a computer, plus native sandbox execution
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:15+00:00'
  input_hash: 224ceaace493b3c73143854a67ec10f919ef2f1a036bdd6e1e277f761ffc4cca
---

# The next evolution of the Agents SDK

OpenAI's official blog introduces the updated Agents SDK, giving developers a model-native harness and native sandboxed execution so agents can inspect files, run commands, edit code, and handle long-running tasks in controlled environments. The harness includes configurable memory, sandbox-aware orchestration, Codex-style filesystem tools, and integrations with MCP, skills, AGENTS.md, shell, and apply_patch primitives. The sandbox supports bring-your-own or built-in options (Blaxel, Cloudflare, Daytona, E2B, Modal, Runloop, Vercel) and uses a Manifest abstraction to mount local files plus AWS S3, Google Cloud Storage, Azure Blob Storage, and Cloudflare R2 data. Separating harness from compute keeps credentials out of the model's code-execution environment, supports snapshots and state restoration, and scales across parallel sandboxes.

## Practical use

Developers can learn the SDK's architecture (harness/sandbox separation), the list of supported sandboxes and storage integrations, and how to set up portable workspaces for agents from prototype to production, to evaluate whether to adopt the SDK for agent infrastructure.

## Evidence and limitations

The new harness and sandbox capabilities launch with Python only; TypeScript support is planned for later, and features like code mode and sub-agents are still in development. Customer quotes are self-reported by testing customers and actual results need developer verification; pricing is per token and per tool use.

[Source](https://openai.com/index/the-next-evolution-of-the-agents-sdk)
