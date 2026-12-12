---
article_id: f77cad6a746f54dd9578
source_content_hash: cafd76acb719bab8ba49082f88417cd880f0066256cb32ecc20a93d8d2c6c20f
source_summary_hash: 43734f81aa6e1b4630060d21c0ffed3ad32c2e0216c0e4f50c8b8d2911b02394
generated_at: '2026-12-12T02:55:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Fast, Data-driven Congestion Management using
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:56:45+00:00'
  input_hash: 6e80609742c2103e0c4d348228b3ddff1aeb6bc5127a8864bf3a1a3d00fd564b
---

# Fast, Data-driven Congestion Management using Phase-shifting Transformers

Google DeepMind's CANOS-PST is a graph neural network that mitigates transmission line overloads by optimizing discrete phase-shifting transformer (PST) tap settings after market clearing, with fixed generator outputs. It uses an encode-process-decode architecture with a differentiable Newton–Raphson power flow layer embedded in training, guaranteeing AC power balance by construction, and is trained with an unsupervised constrained-penalty loss including Lagrangian-dual-weighted voltage constraints. Datasets were built from GOC3 networks of 37, 617, and 1576 nodes, generating congestion scenarios via multi-axis random perturbations plus AC OPF, with 27,000 training samples per grid. On the 1576-node network, CANOS-PST reduced total overload by 31%, maximum line loading versus the initial state by 5.1%, and overloaded line count by 21%, staying within 7.6 percentage points of the Relax-then-Round numerical baseline; per-instance solving takes milliseconds, 76x faster than IPOPT and up to 2,456x faster at batch size 256. Voltage violations were small (max about 5.65×10⁻³ pu on the 37-node network).

## Practical use

Useful for a complete design of GNNs with differentiable power flow solvers for AC-constrained optimization with discrete controls: unsupervised training strategy for the mixed-integer problem, implicit gradient implementation, congestion scenario data generation pipeline, and evaluation protocol and metrics (total overload, maximum line loading, overloaded line count, voltage violations) against Relax-then-Round and Fixed-PSTs baselines.

## Evidence and limitations

Results are based on GOC3 synthetic grids with randomly perturbed scenarios, not real grid operational data; only static base-case snapshots are considered, with no N-1 contingency analysis or multi-period optimization, and PSTs alone cannot eliminate all congestion (residual overloads need topology reconfiguration, bus switching, and redispatch). The report claims CANOS-PST converged on all test samples while IPOPT baselines had lower convergence rates on the 1576-node network (Fixed-PSTs about 79.4%, two-stage Relax-then-Round about 59.7%), with some metrics reported on the subset where both methods converged; results are averaged over 10 random seeds and are research-report conclusions, not a deployed system.

[Source](https://arxiv.org/pdf/2612.08029)
