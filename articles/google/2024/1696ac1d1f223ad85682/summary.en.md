---
article_id: 1696ac1d1f223ad85682
source_content_hash: aaa8b237b3ccc8618421013dbe392764d737235ba0754f89ec506b7df179cfda
source_summary_hash: d68d4db21caf7faa19d9a3fd55f13aaf07871979178d5bb55dfe219ee1bbb407
generated_at: '2026-11-16T11:06:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: FermiNet was the first demonstration of deep learning for computing
  the energy of atoms and molecules
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:23+00:00'
  input_hash: 3eb1383e9aafa4ef5feeb2a9d513f1069b6eeb360cb0971e92f667dc0a511dc0
---

# FermiNet: Deep learning for quantum physics and chemistry from first principles

The blog introduces FermiNet (Fermionic Neural Network), published by DeepMind in 2020, a neural network architecture antisymmetric under electron exchange, designed to represent quantum wavefunctions of many-electron systems. Combined with variational Monte Carlo (VMC), FermiNet captured 97%–99.8% of the correlation energy on first-row atoms and molecules up to 30-electron bicyclobutane, and outperformed coupled cluster baselines on stretched-bond benchmarks N2 and H10. A follow-up published in Science in August 2024 proposes a new method for excited states, achieving a 4 meV mean absolute error on the carbon dimer.

## Practical use

Helps computational physics and chemistry researchers understand how to represent antisymmetric wavefunctions with neural networks and train them via VMC; the code is open-sourced for reproduction and extension to atomic and molecular energy problems.

## Evidence and limitations

Results are research-report figures, with accuracy measured as fraction of correlation energy captured and relative benchmark comparisons; the excited-state method is benchmark-validated but the blog reports no real chemical applications; the blog does not claim readiness for production-scale materials design workflows.

[Source](https://deepmind.google/blog/ferminet-quantum-physics-and-chemistry-from-first-principles)
