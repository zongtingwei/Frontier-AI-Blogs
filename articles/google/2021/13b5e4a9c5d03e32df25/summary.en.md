---
article_id: 13b5e4a9c5d03e32df25
source_content_hash: b8c7f9c9edbfaff621f5c92ef1156791c13fed774e679f1bc47da0be7dca4f80
source_summary_hash: 1914b8e473be802026f16865da3fefc79f25c7595a426ca44978a120e2c166a6
generated_at: '2026-11-16T15:50:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We present a novel delayed inner product algorithm for quan- tum trajectories
  which can result in an order of magnitude speedup for low noise simulation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: f546397bca7301bd5828a9863585e036a0bb32af319e484d35199756b936f2e7
---

# Simulations of Quantum Circuits with Approximate Noise using qsim and Cirq

This report describes the open-source high-performance statevector simulator qsim and its use as a backend for Cirq. qsim uses single-precision arithmetic, gate fusion (typically f=4), SIMD vectorization (SSE/AVX2/AVX512), and CUDA GPUs; runtime grows exponentially with qubit count and roughly linearly with circuit depth and noise strength, with memory of 8·2^n bytes — at the time, up to 32 qubits on a single cloud GPU and 40 qubits on high-memory VMs. It introduces a delayed inner product algorithm for quantum trajectories that uses singular value lower bounds on Kraus operators to defer operator application, giving roughly an order-of-magnitude speedup for 27-qubit circuits at low noise. Multi-node simulation uses an HTCondor cluster deployed via Terraform on Google Cloud Platform with autoscaling. The report also builds an approximate noise model from QCS calibration data (decay and dephasing, parallel readout errors, fSim gate coherent errors, depolarizing errors) and compares it on three experiments — Fermi-Hubbard dynamics, QAOA, and non-interacting fermion dynamics — showing it matches real hardware data better than a simple depolarizing model. A Z2 gauge theory multi-node example showed hardware errors dominating discretization/theory errors at the time.

## Practical use

Useful for understanding qsim/Cirq performance optimizations (gate fusion, SIMD, GPU), the accelerated trajectory-based noise simulation algorithm, and how to set up single- or multi-node noisy simulation workflows on GCP; also a reference for building device noise models from RB/XEB calibration data when prototyping NISQ algorithms.

## Evidence and limitations

Numerical results reflect the qsim version, GCP machine types, and QCS calibration data as of the November 2021 report; hardware, software, and cloud configurations may have changed since. The delayed inner product speedup depends on low noise and Kraus operator structure, weakens at high noise, and can hinder gate fusion; the noise model is approximate (ignoring factors like correlated errors), comparisons use specific circuit instances, and Monte Carlo trajectory statistical error shrinks only as 1/√r, requiring thousands of trajectories.

[Source](https://arxiv.org/pdf/2111.02396)
