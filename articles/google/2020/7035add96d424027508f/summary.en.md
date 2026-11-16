---
article_id: 7035add96d424027508f
source_content_hash: 9082a480ecca9c5398b8629182dec8d805b9465b0fb4bcd14723b4d946105aea
source_summary_hash: 1727dcb43c252868b5ea61508fc05346a14c5f4b761238fc1ec7f309ab805865
generated_at: '2026-11-16T11:21:13+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: They allow researchers to explore quantum algorithms under idealized
  conditions and are more readily available.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:13+00:00'
  input_hash: 9709312627855fe6720730a3ccfec10557d844b3e52215dd103024f82c855eaf
---

# qsim: An Open-Source Simulator for Developing and Testing Quantum Algorithms

The blog introduces qsim, an open-source quantum simulator that helps researchers write and debug quantum algorithms under idealized conditions and prepare experiments for real hardware; Google stated that it could then simulate around 30 qubits on a laptop and up to 40 on Google Cloud. Google used it to test algorithms and processors and, together with Cirq and TensorFlow Quantum, to train quantum machine learning models involving hundreds of thousands of circuits; existing Cirq algorithms could use qsim through a one-line code change in Colab.

## Practical use

The article provides a reference for quantum circuit development, debugging, and benchmarking, and explains how qsim works with tools such as Cirq and TensorFlow Quantum.

## Evidence and limitations

The article describes quantum simulation on classical computers, not additional capabilities of physical quantum hardware. Simulation capacity and speedup are claims made by Google at the time; the article provides no specific hardware configurations, runtimes, or complete benchmarks. Simulation under idealized conditions does not directly establish performance on noisy hardware.

[Source](https://blog.google/innovation-and-ai/products/qsim-explore-quantum-algorithms)
