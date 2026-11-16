---
article_id: a5712b59fc8b143e0103
source_content_hash: 231bfde849bafb4cff5aadd8c1bed951b206ef91cbd8e64f6c10880bbfa0702a
source_summary_hash: 982a881b4215294f7dcc782fb49a8e4396c6fb684f325217a12da7c4741edf45
generated_at: '2026-11-16T15:49:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: TORAX solves the coupled equations for ion heat transport, electron
  heat transport, particle transport, and current diffusion
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 20d77c407aae77e657b2961d42ccfd35fe9705790db9b0eec399273b7a9be683
---

# TORAX: A Fast and Differentiable Tokamak Transport Simulator in JAX

This technical report introduces TORAX, an open-source, differentiable tokamak core transport simulator developed by Google DeepMind, implemented in Python and JAX. It solves coupled 1D PDEs for ion heat transport, electron heat transport, particle transport, and current diffusion, discretized with finite volumes (Peclet-weighted power-law scheme) and theta-method time integration, offering linear (predictor-corrector), Newton-Raphson, and jaxopt-based solver options with fixed or adaptive time steps. Physics modules include CHEASE and circular geometry models, constant/critical-gradient/QLKNN10D (a QuaLiKiz neural network surrogate) transport models, Sauter neoclassical model, ion-electron heat exchange, D-T fusion power (Bosch-Hale parameterization), ohmic heating, Gaussian auxiliary heating and particle sources, and H-mode via adaptive source terms. JIT compilation enables fast runs: simulating an 80-second ITER current ramp on a 48-core AMD EPYC node takes about 15.6 s compile and 22 s run with Newton-Raphson, and about 4.5 s compile and 6.5 s run with predictor-corrector, achieving faster-than-real-time simulation (though resolving fast transients is slower). Benchmarks against the RAPTOR code show profile NRMSDs of roughly 0.03%–1.1% for an ITER L-mode steady-state scenario, ~2.5% maximum transient temperature deviation, and 3.5%–4% NRMSD in temperature trajectories for dynamic current up/down scenarios. The differentiable PDE residuals support gradient-based solving; forward sensitivity analysis (state gradients with respect to inputs) is planned but not yet implemented.

## Practical use

Useful for understanding TORAX's numerical methods, physics model composition, and solver options; for tokamak scenario modeling, pulse design, controller design, or ML surrogate coupling, its benchmark data and configuration examples (such as the report's ITER L-mode Python config dictionary) can help assess applicability and reproduce setups.

## Evidence and limitations

Validation relies only on code-to-code comparison with RAPTOR for ITER-like L-mode scenarios with constant transport coefficients, with no comparison to experimental data; QLKNN10D is reliable only within its validity range, and core MHD, sawteeth, and electromagnetic modes require manually prescribed fixed-transport regions. It currently supports only a single main ion species, uniform grids, CHEASE/circular geometries, and lacks a radiation model; forward sensitivity analysis and persistent compilation caching are not yet implemented, and the runtime figures come from the specific hardware and configuration described in the report.

[Source](https://arxiv.org/pdf/2406.06718)
