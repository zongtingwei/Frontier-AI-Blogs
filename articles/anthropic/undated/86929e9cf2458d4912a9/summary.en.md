---
article_id: 86929e9cf2458d4912a9
source_content_hash: 3d3973247880bb67e8cfd98ba874c9f779671c7d6157cac53ea0033cbc678dd3
source_summary_hash: 331340be221cf0555d0347b22fe72d877aa0f34325248bb8c7e91dbe3edaf43e
generated_at: '2026-11-13T10:52:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Dust redesigned its execution loop to support up to 24 tool calls per
  run.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:24+00:00'
  input_hash: 0f866484c0156b0eb51faccac7013bc7688d7eccf9b8da9be279bad5641974c1
---

# Dust enables agents to go deeper at lower cost with Claude

This case study describes Dust's enterprise agent orchestration built around Claude, with an execution loop supporting up to 24 tool calls per run for long-running research across data warehouses, the web, and internal documents. To control repeated-context costs, the team uses three-tier prompt caching (global, workspace, user); the company reports cache-read share of input tokens rising from about 30% to 65%, total model spend down 18-19%, roughly $10,000 saved per day. The platform acts as both MCP client and server to connect tools and agents.

## Practical use

Offers concrete cost-optimization reference for long-running agents, especially layered caching, tool-call limit tuning, and enterprise integration with permissioned retrieval and auditing.

## Evidence and limitations

Cost and usage data are company-reported and influenced by traffic and context-reuse patterns; deeper tool calls don't mean higher task accuracy, and no independent reliability evaluation is given.

[Source](https://claude.com/customers/dust)
