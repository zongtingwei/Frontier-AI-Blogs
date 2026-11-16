---
article_id: 236bac21cf22ca03adfe
source_content_hash: c2b63087dd3d4c99e2d5b08127e7646c0631cfaecd8a00a27517b61cc7550b85
source_summary_hash: 3932fa1ea66d313eca2f39a37e13a56b22b3a72d979e019ad32eee2a9a6ebbf4
generated_at: '2026-11-16T07:19:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Hyra 2.0 aims to take this one step further by
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T07:20:43+00:00'
  input_hash: 644232b96c132aeb22c5806cde9db259d96514aab99f4a1c3e84c01a1ba77a2a
---

# Hyra 2.0: The Next Step for Auto Research

Tencent Hunyuan's Hyra 2.0 shifts the general research-agent direction from directly solving problems to building and improving reusable scientific tools. The system uses an Overall/Mission/Worker three-layer architecture, plugs into real R&D environments, and combines a persistent task queue, a Research Board, independent review, and a shared knowledge base called Books. Company-reported early results include HyInv (a 1.96M-parameter inverse folding model generating 57x faster than ProteinMPNN), HyPLM-Flash (a 650M-parameter protein language model averaging third place across 35 benchmarks), the molecular force field foundation model HyFF (all five sizes on the accuracy-speed Pareto frontier), the HyProver math proof workflow, HyQEC for quantum code construction (a [488,123,22] code improving kd²/n by ~48% over the prior record), a self-designed "spiral staircase hand" mechanism, XiangShan processor performance optimization (5.79% geomean improvement in score per GHz), and discovery of 10 bugs.

## Practical use

Shows concrete system design and results for automated research moving from one-off problem solving to tool building; a GitHub repo will release HyInv, HyPLM, and other artifacts usable as reference or for reuse in protein design, molecular simulation, quantum error-correcting code comparison, and processor development.

## Evidence and limitations

All results are company-reported and some await independent verification; a technical report is claimed to be released separately but is not attached. The Spiral Staircase Hand result is simulation-only, HyPLM and HyFF comparisons are limited to the public models listed, and the HyQEC record holds only under specific constraints (non-CSS codes with check weight at most 8).

[Source](https://hunyuan.tencent.com/hyra2)
