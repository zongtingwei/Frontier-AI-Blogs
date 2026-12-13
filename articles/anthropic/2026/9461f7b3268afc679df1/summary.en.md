---
article_id: 9461f7b3268afc679df1
source_content_hash: 4c18520fe2797e3459b3cce560b0607d72d530c95e0c480bed9a56e32711f0f9
source_summary_hash: bb330c88c70768a6d71cbaeb4c47968a172fab5bb9b5335fd7a6a92d42e58512
generated_at: '2026-12-13T12:40:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it works for longer on its own, it tells you plainly what it did, and
  it thinks before every reply
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:13+00:00'
  input_hash: b44c66788bc208a34bc60592c01553eba906c1f212d90547ba18783c4768715c
---

# Getting the most out of Opus 5.5 in Claude and Claude Code

The guide covers using Opus 5.5 in the Claude app and Claude Code: state the full task and completion criteria in one message, drop prompts like "think carefully" (the model thinks before every reply), and send supplementary instructions while long tasks run. It also recommends writing in CLAUDE.md when the model should stop and ask, splitting large tasks like audits across parallel subagents, saving task lists to files, and having the model review diffs before human review.

## Practical use

Works as a practical prompt handbook for Opus 5.5, with example prompts to apply directly for code migration, code audits, diff review, image understanding, and speeding up long conversations; includes steps for switching models after a safety block and a pre-flight checklist for long tasks.

## Evidence and limitations

Content is official usage guidance; some claims (faster reply start, hours-long coding runs, fewer false positives than Opus 5 at low effort) come from vendor-reported tests and early user feedback rather than independent evaluation. Fast mode is a research preview billed at higher token rates, and bio/cyber safety blocks may misflag legitimate work.

[Source](https://claude.dev/blog/getting-the-most-out-of-opus-5-5)
