---
article_id: 3690547d3dfd3d80e37f
source_content_hash: c97d84d07e3721570a301fcd74b5ad02c13cb340dd4c8617b7b7e8e487eafb50
source_summary_hash: f4f7921d550e7bbe754a1c745401c99ca5fc05a5a75c6ccaef6bb4f9c4423fff
generated_at: '2026-11-13T10:52:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: That agent plans a solution, implements the code change, and creates
  a pull request.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:02+00:00'
  input_hash: 9eab816a32e470b06f32dd4810c018fcde19dd3b84911e76bab291251bc774c2
---

# How Sentry built end-to-end bug fixing with Claude Managed Agents

Sentry integrated Seer's root-cause analysis with Claude Managed Agents: diagnosis first combines source code, errors, logs, and metrics, then a coding agent plans changes, implements code, and creates a pull request for developer review and testing. The company says the managed runtime handled sandboxing and lifecycle management, letting one engineer complete the initial integration in weeks and reducing the burden of maintaining custom agent infrastructure.

## Practical use

Provides an architecture reference for extending monitoring platforms toward automated fixes: explicitly handing diagnostic context to a coding agent while keeping developers in charge of review, testing, and merging.

## Evidence and limitations

Integration speed and operational benefits are company-reported, with no fix accuracy, actual merge rates, or controlled experiments given. Creating a reviewable PR does not mean the bug is solved; the earlier Vertex AI data-residency statement does not directly cover the new managed flow.

[Source](https://claude.com/customers/sentry)
