---
article_id: e11fcea9cd94bb207930
source_content_hash: aefdf26a70952c2d833bc7bc09e528d5ee84140fa6d1d306c4a09af00b03faa2
source_summary_hash: 11f15261e0ed5446ec152eb58d7050811db8759663151b3d6f7466a45a6a81b5
generated_at: '2026-12-03T01:54:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: For a small group of cyberdefenders and infrastructure providers, we’re
  also launching
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:43+00:00'
  input_hash: c7f670f3cdc19b5c57cde75b40c9196cca97f11416c25049106c2888e13a4bc3
---

# Claude Fable 5 and Claude Mythos 5

Anthropic released Claude Fable 5, a Mythos-class model for general users, and Claude Mythos 5, built on the same base but aimed at cyberdefenders in Project Glasswing with some cyber protections removed. Fable 5 includes safety classifiers that route requests touching cybersecurity, biochemistry, and model distillation to Claude Opus 4.8, with the vendor stating over ~95% of sessions avoid fallback. Benchmark claims cover software engineering, knowledge work, vision, and long context, plus company-reported cases: Stripe's migration of a 50-million-line Ruby codebase, ~10x faster internal protein design, and Mythos 5 independently completing a single-cell genomics study across 138 species. Pricing is $10 per million input tokens and $50 per million output tokens.

## Practical use

Useful for understanding the release scope, the safety classifier's coverage areas (cyberattacks, biochemistry, distillation), the 30-day data retention policy, and phased subscription availability; relevant for assessing Mythos-class model safeguards and false-positive tradeoffs.

## Evidence and limitations

Performance figures are mostly company self-reported (Stripe, IMC, Hebbia) or vendor internal evaluations. Protein design candidates and molecular biology hypotheses are early-stage with only one hypothesis independently corroborated and no clinical outcomes; the genomics results are planned for publication but not yet published; classifier evaluations did not include attempts to evade protections, and the UK AISI made progress on generic jailbreaks during a brief test.

[Source](https://www.anthropic.com/news/claude-fable-5-mythos-5)
