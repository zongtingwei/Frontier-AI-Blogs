---
article_id: 05db8ce19b960411a866
source_content_hash: 6ab7c86f5ad67e759171439197aa710f85d69ad7ef2d8c72b0bee2b91c22c0e0
source_summary_hash: 93222965d02ef7afd14fdfef9e5b115be51d88190d8a0f69bbccb8caec42d29b
generated_at: '2026-11-13T10:52:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: One sub-agent handles memory retrieval, pulling from a bank of information
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:24+00:00'
  input_hash: 17a355c02ad8f46b70683dcd0f4d6a9cf41b09e4b8dad987d665d2a0448df9c5
---

# Greptile builds truly agentic code review with Claude Agent SDK

Greptile replaced fixed pipeline orchestration with the Claude Agent SDK, letting its code review agent autonomously investigate similar functions, commit history, and pull request context based on new leads. The system ran on Opus 4.5 at the time, using sub-agents to retrieve team conventions and project memory and hooks to ensure every changed file is checked; the company reports a cache hit rate near 90%, lowering costs and freeing the engineering team to focus on review tooling.

## Practical use

Gives concrete design guidance for code review agents: combine dynamic investigation and contextual memory with deterministic file-coverage checks, and use caching to control deployment costs.

## Evidence and limitations

Cache hit rate does not indicate defect detection rate; cost and development speedup are mostly company-reported, and anecdotal defect cases and customer testimonials cannot substitute for systematic accuracy, false-negative, and false-positive evaluation.

[Source](https://claude.com/customers/greptile)
