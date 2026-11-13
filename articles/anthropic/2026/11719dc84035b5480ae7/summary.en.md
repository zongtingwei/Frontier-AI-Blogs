---
article_id: 11719dc84035b5480ae7
source_content_hash: 4f46039b0bf7b68492cc8fdf6c688766ba4b5077f49cfcb38057142af1c207f3
source_summary_hash: b82c28430e11e2e2713cd8a767c7e61c34d2f72b2d158531d1b73d850a4dc7f6
generated_at: '2026-11-13T10:47:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The harness that calls Claude runs separately from the sandbox where
  code executes,
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:04+00:00'
  input_hash: 2c66f8295477029f02c12cb26a060ca357d564a03e9d2f1c0062f64e380dac93
---

# The evolution of agentic surfaces: building with Claude Managed Agents

The article traces the evolution from single-turn APIs and self-built execution loops to the Agent SDK and Claude Managed Agents, focusing on production concerns of state, scaling, credentials, and observability. Managed Agents separate agent control logic from the code-execution sandbox, connected by a persistent event log, and add credential vaulting, session recovery, and self-hosted sandbox capabilities. Official internal testing claims first-token latency dropped about 60% at p50 and over 90% at p95, with customer launch cases cited.

## Practical use

Helps compare the engineering trade-offs of self-built loops, SDKs, and managed services, and understand designs for credential isolation, resumable sessions, and private-network tool access.

## Evidence and limitations

Latency figures are official internal tests without full benchmark configurations, and customer time savings and launch speed are case anecdotes. Self-hosted sandboxes control where code executes but do not mean model inference runs in the customer's environment, and credential isolation does not eliminate all security risks.

[Source](https://claude.com/resources/articles/building-with-claude-managed-agents)
