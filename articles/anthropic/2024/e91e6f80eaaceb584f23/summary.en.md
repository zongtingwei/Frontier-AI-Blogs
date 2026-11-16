---
article_id: e91e6f80eaaceb584f23
source_content_hash: 38130fd3785821abd42bd6b278d735f7dc0ed7cdf04a84318f52b54e3825af5f
source_summary_hash: 713f23d1437b902dfa99e72f8b795a9e39e7ed64ca4885658a1fab857bfee730
generated_at: '2026-11-16T06:36:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude 3.5 Sonnet solved 64% of problems, outperforming Claude 3 Opus
  which solved 38%.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:29+00:00'
  input_hash: d88a936db108ca0d52c8ea1631e39ab52bb94bf587442e4f68a7fe244b3ea43c
---

# Claude 3.5 Sonnet

Anthropic released Claude 3.5 Sonnet, officially reporting it runs twice as fast as Claude 3 Opus and solves 64% of problems in an internal agentic coding benchmark (fixing bugs and adding features in open-source code), versus 38% for Opus. The company also reported improved chart understanding and transcription of text in low-quality images, with 200K-token context supported at the time. A companion Artifacts preview places code, documents, and web designs in a dedicated window beside the conversation for viewing, editing, and continued refinement.

## Practical use

Useful for understanding how this version positions itself for code maintenance and migration, chart interpretation, and content collaboration, and for borrowing the benchmark's task format when designing tests for your own workloads.

## Evidence and limitations

Performance and speed claims are company-reported, and internal benchmark results do not directly represent real-world project success rates; autonomous code writing and execution depend on instructions and tooling. Artifacts was a preview at the time, and team shared spaces and Memory were planned or exploratory, not delivered features.

[Source](https://www.anthropic.com/news/claude-3-5-sonnet)
