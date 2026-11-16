---
article_id: 161a445b18b999a65e32
source_content_hash: d002cfd78e20ce909411d2cfee4504bf795364b98d2cdfdc7e70386c476c6e45
source_summary_hash: 919540748075be94828f36887d55e8e305ce2e694e876daa22c750019723f666
generated_at: '2026-11-16T15:51:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our results show it can be trained to accurately simulate the physical
  trajectories of
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: b5573fa1b254ea088df234fab37f8d1a9cff8848611446063caf72fc773e3bb6
---

# Interaction Networks for Learning about Objects, Relations and Physics

The report presents the interaction network (IN), which represents a system as a graph with attributed nodes (objects) and edges (relations), uses a relation model φR to predict each interaction's effect, aggregates these and applies an object model φO to predict next-step dynamics, with an optional φA to infer abstract properties such as potential energy. The model was trained and evaluated on three 2D domains simulated by a physics engine: n-body gravity (trained on 6 bodies, tested on 3/6/12), bouncing balls in a box (trained on 6 balls, tested on 3/6/9), and a string of spring-mass particles with rigid-body circle collisions (trained on 15 particles with one end fixed, tested with varying counts and fixings). Data came from 2000 scenarios of 1000 steps each, sampling 1 million training pairs, with fR a 4-layer 150-unit MLP and fO a 1-layer 100-unit MLP trained with Adam. One-step test MSE was far below constant-velocity baselines, flat MLP baselines, and IN variants without interactions (n-body 0.25 vs 79/76, balls 0.0020, string 0.0011); training on single-step prediction alone allowed rolling out thousands of visually plausible steps, the model generalized automatically to systems with more or fewer objects, and energy estimation clearly beat the MLP baseline (n-body MSE 1.4 vs 19). The authors claim it is the first general-purpose learnable physics engine.

## Practical use

A classic technical reference for combining graph neural networks with object-centric physics simulation: how to explicitly model object relations via graph-structured input, achieve combinatorial generalization over varying object and relation counts through function sharing, and use concrete stabilization tricks for long rollouts such as noise injection and L2 regularization effect matrices.

## Evidence and limitations

All results are based on 2D simulation data from a custom physics engine with artificially set parameter ranges, not real observations or image inputs; n-body and collision systems are chaotic, so long rollouts accumulate small errors and are only visually plausible rather than accurate to ground truth. The model requires relations as explicit input with no perception front-end, and the report notes future work such as pruning negligible interactions for large-scale systems.

[Source](https://arxiv.org/pdf/1612.00222)
