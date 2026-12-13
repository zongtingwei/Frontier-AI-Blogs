---
article_id: 11719dc84035b5480ae7
source_content_hash: 9ac8ae6c627e932313862768bd55216f19bf24736604fc0998fd30757e615899
source_summary_hash: 48823066fffef426d87cf2ce7b49b4f6f94008a68e2876c9a45078f9ac53e4e7
generated_at: '2026-12-13T12:41:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The harness that calls Claude runs separately from the sandbox where
  code executes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:49+00:00'
  input_hash: 27dea973cb8e9c0ea66504ff02bb5fd845309865b4528f56e19192f80135d50f
---

# The evolution of agentic surfaces: building with Claude Managed Agents

The blog introduces Anthropic's Claude Managed Agents, a set of composable APIs for building and deploying production-grade agents. Its core architecture decouples the agent harness that calls Claude from the sandbox where code executes, connecting the two via an append-only session event log, with supporting features including Vaults credential management, session persistence, and observability. Anthropic reports that this architecture cuts first-token latency by about 60% at the median (p50) and over 90% in the slowest cases (p95); cited customers include Notion, Rakuten, Sentry, Asana, and Atlassian.

## Practical use

Helps developer teams understand the architectural evolution from API to Agent SDK to Managed Agents, and the operational concerns of deploying agents in production: harness hosting, session management, execution isolation, credential security, and observability. Readers can use it to evaluate whether to outsource harness maintenance to a managed service and to learn about configuration options such as self-hosted sandboxes, MCP tunnels, and Vaults.

## Evidence and limitations

Latency figures come from Anthropic's own testing, and customer efficiency claims (e.g., Notion reducing roughly twelve hours of work to twenty minutes) are company-reported and independently unverified. The blog is a product introduction with no third-party benchmarks or cross-model comparison details.

[Source](https://claude.com/resources/articles/building-with-claude-managed-agents)
