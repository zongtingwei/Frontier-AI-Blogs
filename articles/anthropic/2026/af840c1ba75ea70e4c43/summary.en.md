---
article_id: af840c1ba75ea70e4c43
source_content_hash: f969c8089c1ba9ed4fc9261fa3c6e24220829410209dc072ec2cb38b80f15651
source_summary_hash: 8c6cde47cd81f3bac1494c76b7cf29c2889bf6dfd80826174db65db9eafcd146
generated_at: '2026-11-24T06:04:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a neuron will contribute two unrelated concepts at once in about 1%
  or fewer of the cases
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:05:40+00:00'
  input_hash: 9fcae8d5a102fad68070ef1198304690bf3eb761076cd1901ff74a2344d54532
---

# Returning to the Neuron Basis for Interpretability, Part 1: Answering Three Objections

The post revisits three observations that led interpretability research to abandon a neuron basis: polysemantic neurons, cross-layer representational drift, and distributedly stored facts. Using J-lens readouts of each MLP neuron's output vector written to the residual stream plus intervention experiments, it finds that a single activation contributing two unrelated concepts occurs in about 1% or fewer of sampled cases; neuron output vectors keep roughly the same meaning across most layers; and tracking 18 facts in Llama-3.1-8B-Instruct shows facts travel multiple paths and require removing 44 to 273 neurons to erase, but the involved neurons remain fact-related and readable.

## Practical use

Helps explain why neuron-based explanations and analysis remain feasible, and informs the design of fact-editing and unlearning methods—for example, the post notes that editing mid-layer topic tokens misses book-author facts because answers are added in later layers.

## Evidence and limitations

Results cover four models from 8B to 32B parameters with no scaling study; J-lens readability is only a proxy for interpretability with known flaws; ablations show which neurons are necessary, not sufficient.

[Source](https://alignment.anthropic.com/2026/neuron-basis-theory)
