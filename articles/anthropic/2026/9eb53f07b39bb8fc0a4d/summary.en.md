---
article_id: 9eb53f07b39bb8fc0a4d
source_content_hash: 4233dc1dd649f00a7c8918519f23fa8de2eae10b8e127be5c5fd43f4b7d86c8c
source_summary_hash: 0391632160c0a6a6ff9c93ec2f859fbdba19666abf67f47b2b0be194af7d5473
generated_at: '2026-12-22T05:58:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it can read drawings and screenshots more reliably, it's much better
  at anything visual
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:50+00:00'
  input_hash: ed5f7c84a427f7f1c8d4470de3a33483ac6844618b4f00490284232ac32f8a61
---

# Getting the most out of Opus 5.6

A guide to Opus 5.6 covering large tasks, image input, and controlling long-running tasks. Comparing Opus 5.5 and 5.6 on identical prompts, the blog reports 5.6 improvements in reading drawings and screenshots, 3D and animation work, and precise mouse operations: e.g., all 31 spot-checked quantities across 12 maintenance drawings were correct in five runs, a 144-piece puzzle was completed in all five runs (5.5 never finished once), and a circuit board revision passed 70 checks. The article gives five tips (give the full task with a self-check method, provide sketches/screenshots directly, allow follow-up questions, specify test counts, and have Pro users start with simple tasks), plus using CLAUDE.md to limit excessive self-checking, a model selection table, and API settings advice.

## Practical use

Readers can use the prompt templates to hand large tasks, drawing/screenshot input, and performance-optimization work to the model, and apply the CLAUDE.md example to control test rounds and runtime; API users get recommendations on max_tokens, compaction budget, caching, and thinking settings.

## Evidence and limitations

All comparisons come from the vendor's own self-designed tasks (e.g., puzzles, chess engines, a simulated container port) with few runs, so they are self-reported figures, not third-party benchmarks; results depend on the specific test conditions and will vary by task.

[Source](https://claude.dev/blog/getting-the-most-out-of-opus-5-6)
