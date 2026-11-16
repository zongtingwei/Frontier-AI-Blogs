---
article_id: 16108ef8e2e1d3cee963
source_content_hash: d48bad2fdf6ab2e8f3d3a6aee7cd44a513b3092a2a858a095413ab30e830bd5e
source_summary_hash: 2c36fbfd1e90a0bcdb9d119b4431b8a1479f080808f74f4bd8d7784bb5ebd627
generated_at: '2026-11-16T15:50:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Open-Endedness is Essential for Artificial Superhuman Intelligence
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: e9ef9bf3e2dc54db6061665dcd338b11615a3616396eb8cd269275e8d3f3562c
---

# Open-Endedness is Essential for Artificial Superhuman Intelligence

A Google DeepMind position paper (ICML 2024) arguing that scaling foundation model training on static internet data alone cannot reach ASI, and that open-endedness is a necessary property of any ASI. It formalizes open-endedness relative to an external observer's statistical model: a system is open when its sequence of artifacts is both novel (future artifacts always less predictable) and learnable (longer histories make artifacts more predictable). The paper applies this definition to AlphaGo (open to humans but narrow in domain), AdA (novelty plateauing after about a month), POET (limited by environment parameterization), and contemporary foundation models (fixed data distributions make them not open). Section 3 proposes four paths to open-ended foundation models—RL exploration, self-improvement, task generation, and evolutionary algorithms (e.g., FunSearch, Eureka); Section 4 discusses five categories of safety risks, including AI creation and agency, human understanding and steering, societal adaptation, and emergence risks.

## Practical use

Useful for understanding a formalized framework of open-endedness and concrete research directions combining evolutionary algorithms, automated curricula, and self-improvement loops with foundation models. The safety section provides a checklist for human oversight, controllability, and societal impact when designing open systems.

## Evidence and limitations

This is a position paper, not experimental research: claims about ASI are opinions and speculation, and the open-endedness definition depends on the observer's choice and requires a pre-fixed loss function. Cited results such as AdA's novelty plateau and FunSearch's mathematical discoveries come from their original papers under specific conditions.

[Source](https://arxiv.org/pdf/2406.04268v1)
