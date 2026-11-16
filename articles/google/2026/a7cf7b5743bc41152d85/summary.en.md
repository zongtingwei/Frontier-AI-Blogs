---
article_id: a7cf7b5743bc41152d85
source_content_hash: 80881ac4c654e3df9aef23513ce63033808346a1290996898f8f3c8829e3d554
source_summary_hash: 335b5f349ec1aded13e49f343bf60e81b31f317537862761f19d7e36be9bb6bd
generated_at: '2026-11-16T12:48:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reducing errors about 40x compared to without it
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:34+00:00'
  input_hash: b61b99c68e7f889abdd730047c1601ae7002a3d1ede48f23ea2fdd86c052192d
---

# Google demonstrates magic state cultivation on its Willow processor, opening a quantum computing bottleneck

The blog reports that Google Quantum AI experimentally demonstrated "magic state cultivation" on its Willow processor: injecting a noisy state into a small chip region and running coordinated measurements to filter errors, the protocol reduced errors about 40x versus un-cultivated states and achieved T-states with a record 99.99% logical fidelity, published in Science. The team overcame lab noise from electrical equipment drift and temperature variation that invalidated their benchmark, inventing a new benchmarking technique that uses cultivation to measure itself, and showed grafting of states from a distance-3 color code to a distance-5 surface code. Magic states were previously estimated to consume up to 95% of a quantum computer's capacity, making this a key bottleneck.

## Practical use

Explains the magic state bottleneck, the cultivation protocol's experimental details, and the color/surface code grafting scheme — relevant to quantum error correction researchers and engineering teams.

## Evidence and limitations

The 40x error reduction and 99.99% fidelity come only from this experimental setup on the Willow processor; the blog states larger-scale demonstrations are still needed for practical quantum computing, with many technical challenges remaining.

[Source](https://blog.google/innovation-and-ai/models-and-research/quantum-computing/magic-state-cultivation-quantum-computing)
