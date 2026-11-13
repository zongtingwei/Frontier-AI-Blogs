---
article_id: 6cce8a7839de26da6528
source_content_hash: d13ca9e61b27157ef9512e16b08450a208c279b1fc81069b179acf6926ebdd18
source_summary_hash: d643e23f677124618fbd5d4191b7b852db76303a961cf76420aa871a430deade
generated_at: '2026-11-13T10:49:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: giving Claude the ability to run Python code in a sandboxed environment
  to produce computational results
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 90355416b87ab95e746b8377a2175d6b86133cb3d13520fba20230207b748d15
---

# New capabilities for building agents on the Anthropic API

The article covers four capabilities then in public beta on the Anthropic API: sandboxed Python code execution, a remote MCP connector, a Files API, and prompt caching up to one hour. They support computation and visualization, external tool access, file reuse across conversations, and context caching in long workflows, reducing developers' infrastructure work. It also covers tool pricing, caching options, and a project-management agent example combining the features.

## Practical use

Serves as an architectural reference for data-analysis or cross-system agents, helping designers account for computation, tool connectivity, file management, and repeated-context costs separately.

## Evidence and limitations

These were beta features and price descriptions at the time; the Files API and code-execution integration is described in future tense, and the caching cost and latency improvements reflect official upper-bound claims for specific long-prompt scenarios.

[Source](https://claude.com/resources/articles/agent-capabilities-api)
