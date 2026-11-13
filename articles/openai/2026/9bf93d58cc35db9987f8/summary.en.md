---
article_id: 9bf93d58cc35db9987f8
source_content_hash: 1ff761410c0cb5794a5f152542cb39660dde4899c18a524269abaf5a253bbe04
source_summary_hash: 870cf8bfd0fd71c3aeb6ea53ddab1502d77a29c50dde78390797e2a46a3fb914
generated_at: '2026-11-13T10:45:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Each configuration performed the same task: collecting six fields
  for each of 32 books'
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:45+00:00'
  input_hash: 15976176596e9a0788813e482d9f103b488d815bdc66047333a7d065d76a6208
---

# Asana cuts model costs 76x in browser tests with GPT-6.1 Sol

The article describes Asana's browser agent experiments using GPT-6 Astra in Codex, optimizing the workflow by caching browsing history, increasing text retention, and batch-deleting screenshots. Across 144 tests of a fixed book-catalog collection task, optimized GPT-6.1 Sol had an average estimated model cost of $0.47 and took about four minutes. Relative to the original Model B production configuration, the company reported cost reduced to roughly 1/76 and about five times faster.

## Practical use

Provides reusable cost-optimization ideas: design history trimming together with cache hits, and use controlled-variable experiments to check cost, duration, and answer correctness simultaneously.

## Evidence and limitations

Results come from a corporate case with a task limited to collecting six fields for 32 books, each configuration repeated three times; the 76x figure combines workflow changes and model switching, the baseline included incomplete runs, and costs are estimated model costs only.

[Source](https://openai.com/index/asana-browser-agent)
