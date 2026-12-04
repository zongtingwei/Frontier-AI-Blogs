---
article_id: 2418ad9753f74fb88b46
source_content_hash: 34861d6c7b493e8e575b8eb811908464a182963e96180844649653587568caf6
source_summary_hash: 936e9ce00543dbfa826a99e61a6dd8aa607e5a20309ecaaadcc78c96d8e5af6c
generated_at: '2026-12-04T12:18:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: speeds up its output by as much as 2.5 times
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:19:48+00:00'
  input_hash: 1f683a6c0778185b6fbe610f584557ac8c8a093a5554d71e20b9f1f99d40ec76
---

# Fast mode is now available for Claude Fable 5.2

The changelog announces Fast mode for Claude Fable 5.2, which the vendor says speeds up output by up to 2.5x using the same model with unchanged quality. Pricing is $16 per million input tokens and $80 per million output tokens. It can be enabled by setting speed: "fast" in Messages API requests or via the /fast command in Claude Code 2.1.321 and above.

## Practical use

Readers learn Fast mode's pricing, activation requirements, and exact setup steps for API parameters or Claude Code commands when faster output is needed.

## Evidence and limitations

The information comes only from the official changelog; subscription plans consume usage allowances and must first be enabled by a Team or Enterprise Owner. No benchmark data supporting the quality claim is provided.

[Source](https://claude.com/changelog/fast-mode-fable-5-2)
