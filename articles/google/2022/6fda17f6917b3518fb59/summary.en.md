---
article_id: 6fda17f6917b3518fb59
source_content_hash: 73b06979c85e8c0a487f2ff6e5f2505eb482331e5c3f34666e54765f38530318
source_summary_hash: 2b551ace3078db7a24b4675e0673ab39e9b55cb38203e4692b46f10fd022097d
generated_at: '2026-11-16T11:28:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We feed measurements from our Sycamore processors, such as qubit decay,
  dephasing, gate and readout errors
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:28:03+00:00'
  input_hash: e85758331ff39e24307e10cc86e9d7aa25b94b8dfa1f772934bb081eedf83289
---

# Quantum Virtual Machine: Simulating Quantum Circuits with Measured Processor Errors

The blog introduces the then freely available Quantum Virtual Machine, which combines measured qubit decay, dephasing, gate and readout errors from Sycamore processors with device connectivity to simulate processor-like output. At the time, it supported Weber and Rainbow, could be deployed from Colab and programmed with Cirq 1.0, and avoided hardware queues; tasks beyond Colab’s simulation capacity could be scaled using additional high-performance computing resources.

## Practical use

The article provides a simulation-tool reference for prototyping, testing and optimizing circuits for near-term quantum hardware, as well as designing quantum programming coursework and iterating before using physical devices.

## Evidence and limitations

QVM output comes from model-based simulation informed by hardware measurements, rather than execution on a physical quantum processor. The article links to comparisons with hardware but gives no error metrics or speedup figures, and simulation scale remains constrained by computing resources.

[Source](https://blog.google/innovation-and-ai/technology/research/our-new-quantum-virtual-machine-will-accelerate-research-and-help-people-learn-quantum-computing)
