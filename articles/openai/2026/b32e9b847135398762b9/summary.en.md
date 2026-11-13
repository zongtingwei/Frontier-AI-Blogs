---
article_id: b32e9b847135398762b9
source_content_hash: b44dbc6e7637c022f33987a709e6c65180176e5d4df8c11b54d29de012728a3d
source_summary_hash: db2e7349657094dcbb939563b61e37ff7c6d1c3ebaa4ca12b61936f4fab0b837
generated_at: '2026-11-13T10:46:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'OpenAI hosts and maintains the harness. You choose the agent’s compute
  environment:'
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:50+00:00'
  input_hash: 4c78efdf66dd4fcaf47c365490352856a8879340db348c438ebf5c4ea7a293e0
---

# Introducing the Agents API

OpenAI introduced the Agents API, then in public beta, exposing the agent harness and infrastructure that power Codex to developers for long-running tasks. OpenAI hosts and maintains the harness, while compute environments can be the official sandbox, the developer's own infrastructure, or partner environments; features include automatic context compaction, on-demand tool search, programmatic tool calls, and parallel subagents. The official sandbox supports code, files, and artifacts, with configurable packages, skills, and plugins.

## Practical use

A reference for developers evaluating managed agent architectures, clarifying the division of responsibilities around harness maintenance, compute environment choice, long-task context management, and tool orchestration.

## Evidence and limitations

The article is a public-beta product announcement with no independent data on long-run reliability or performance gains; the stated lack of extra API fees still required paying for tokens and tools used.

[Source](https://openai.com/index/introducing-the-agents-api)
