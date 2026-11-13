---
article_id: 1c3eebc30a31c62872e9
source_content_hash: bae425797e508d84da83883809bf6308587abc018898f8f011a843065582cc5c
source_summary_hash: e93bebaa82b2721e3ed6ce5319df6f3847b3a998fd307b24b81b63152db200a5
generated_at: '2026-11-13T10:45:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The Claude Agent SDK sits beneath Conductor as a general-purpose execution
  harness.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: 3561546190fbc8c1bd0ca1f320a7b3513faa3789d3b8ae1da72bb07cbecaa908
---

# How Cresta turned CX expertise into an agent builder on the Claude Agent SDK

The article describes Cresta's Conductor: the Claude Agent SDK handles context gathering, tool calls, and code execution, layered with customer-experience data, business rules, and evaluation to help teams build and continuously improve agents. The team used build, modify, test-writing, and root-cause-analysis tasks, evaluating the system on outcomes, execution paths, quality, and resource consumption, and re-testing after model or framework updates. Cresta reports initial deployment time was roughly halved in early internal and partner cases.

## Practical use

A reference for industry agent platforms on architecture and evaluation: layering general execution capability with domain knowledge, making deterministic business rules explicit, and capturing experience as shareable skills.

## Evidence and limitations

The deployment speedup is company-reported from early cases, lacking sample sizes or independent controls; the article does not prove critical workflows never fail, and developers still need to keep testing and revising rules.

[Source](https://claude.com/resources/articles/how-cresta-turned-cx-expertise-into-an-agent-builder-on-the-claude-agent-sdk)
