---
article_id: b7eead5eb84ec120fdf9
source_content_hash: f15754655fdd2545952603ea45652aaf5f36cba89534e63695806a2ba9034ce0
source_summary_hash: b949465e178493017df9d136f1cc82067f67088fd98e0ad418d493e84b2e8c0d
generated_at: '2026-11-16T11:05:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the hippocampus represents every situation - or state - in terms of
  the future states which it predicts
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:40+00:00'
  input_hash: fdf739f8918c2fa2d3b94dc0741e57e283f1f1f936c655260ecc126f99cdb6b5
---

# The hippocampus as a predictive map: explaining learning and memory via the successor representation

The blog introduces DeepMind's Nature Neuroscience paper proposing that the hippocampus represents each current state in terms of its predicted future states, forming a compact 'predictive map' (the successor representation). This algorithm combines the flexibility of model-based methods with the computational efficiency of model-free methods: reward and state expectations are separated, allowing rapid adaptation when rewards change without expensive simulation.

## Practical use

Helps readers understand the computational principle of the successor representation in reinforcement learning and its correspondence with neuroscientific findings such as hippocampal place cells, serving as an entry point for research combining model-based and model-free learning.

## Evidence and limitations

This is a theoretical proposal that the blog notes still needs further testing; the authors also note the brain likely coordinates multiple learning systems simultaneously, so the model is one interpretation rather than established fact.

[Source](https://deepmind.google/blog/the-hippocampus-as-a-predictive-map)
