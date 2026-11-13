---
article_id: 8aaa3256f8d3fb389642
source_content_hash: 600cc2245d84c8dd0bb543262972978b652802915fa6138733bc83348d68c930
source_summary_hash: 5dc15a2ae074e6e328b1601710183848a97615e255116c5ab1182f3e22beb8c5
generated_at: '2026-11-13T10:51:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The exercises go through writing down individual weights for attention
  heads, in order to implement algorithms.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:13+00:00'
  input_hash: 1b5fe44c7907e0e488db181647cedbe11a624e112463f70589e82d636b16eb34
---

# Transformer Circuit Exercises

This set of companion exercises has readers write attention head weights by hand to ground understanding of Transformer algorithms in concrete parameters. Starting from the roles of query, key, value, and output matrices, it covers low-rank matrices, cross-layer information transfer, and how two previous-token attention heads compose copy behavior spanning two tokens. Later exercises construct two induction-head mechanisms based on positional pointer arithmetic and copying of prior content, with worked solutions.

## Practical use

Suited for self-study or course exercises, using matrix construction to check whether understanding of the residual stream, attention head composition, and induction mechanisms is concrete and complete.

## Evidence and limitations

The exercises use specified dimensions, basis vectors, and positional encoding assumptions; some constructions do not apply to mechanisms where positional information cannot enter value projections, so they should not be taken directly as the actual circuits of all trained models.

[Source](https://transformer-circuits.pub/2021/exercises/index.html)
