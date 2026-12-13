---
article_id: 86929e9cf2458d4912a9
source_content_hash: 7b1087764fb2a3624dff98ac6a905e063f93f5f583663375bd968bb82a9f96c4
source_summary_hash: f243ef26667bf15d2dc437605bb41e4a3b052ad86b4989f36bd9f0458dd82075
generated_at: '2026-12-13T12:42:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'overall model spend fell 18–19%: roughly $10K saved per day'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:34+00:00'
  input_hash: 3762de5ce2391380b69428d74b275f7b814b10e75fb1ee1be07b2ae1c5a47bab
---

# Dust case study: cutting agent costs and deepening automation with Claude

Dust is a human-AI collaboration platform for enterprises that lets non-engineers build agents in a no-code shared workspace connecting company data and tools. According to the official case study, after adopting Claude Dust used a three-tier prompt caching strategy to raise cache-hit reads from about 30% to 65%, cutting total model spend by roughly 18% (about $10K saved per day) and increasing the per-run tool-call cap from 4-5 steps to over 8, with execution loops supporting up to 24 tool calls. Its Deep Research agent can run for over 10 minutes across data warehouses, the web, and internal sources, and the platform integrates tools as both an MCP client and server.

## Practical use

Shows how an enterprise AI platform lowers token costs for long-running agents via layered prompt caching, and documents engineering practices for deepening autonomous tool use (execution loop restructuring, MCP integration, sub-agent delegation frameworks), useful for cost optimization and orchestration design.

## Evidence and limitations

Figures are company-reported results from Anthropic's official customer case and are not independently verified, including savings and usage metrics like 70% weekly active use. The claimed rise in AI-written code share (roughly 30% to 60-90%) with Claude Code is a Dust internal estimate varying by engineer and may not generalize.

[Source](https://claude.com/customers/dust)
