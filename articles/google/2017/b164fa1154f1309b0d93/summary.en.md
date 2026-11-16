---
article_id: b164fa1154f1309b0d93
source_content_hash: 588b860a16a938b8174c956fd8a388ca14f0b6e466f634f31528c8c46eef1edb
source_summary_hash: 4f4fadcbe9b6d9a947c236ec3de210b0f8eb1b286781dc4f4f135eded7ca5d1f
generated_at: '2026-11-16T11:12:22+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Both of these papers show promising approaches to understanding the
  challenge of relational reasoning
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:22+00:00'
  input_hash: ad1be5990bc14cf78bd0feda8e14c7d59ed4bddf0d778de8b3406b0287339685
---

# Neural Networks for Relational Reasoning and Physical Prediction

The blog presents two papers: a Relation Network that can be added to existing architectures and reasons over learned relations between paired object representations, and a Visual Interaction Network that infers object states from a few video frames and predicts physical dynamics. The former scored 95.5% on CLEVR, compared with 68.5% for standard architectures and 92.5% for humans, and exceeded 95% on 18 of 20 bAbI tasks. The latter accurately predicted hundreds of steps in experiments involving billiards, springs, and gravitational planetary systems, outperforming published models and variants without relational reasoning.

## Practical use

Provides modular network designs, controlled comparisons, and benchmark results for visual question answering, text reasoning, and video-based prediction of object dynamics.

## Evidence and limitations

Results are limited to the listed benchmarks and controlled physical systems. Superhuman performance refers only to the CLEVR metric, and the experiments do not fully establish the blog's broader claims about scalability and generalization.

[Source](https://deepmind.google/blog/a-neural-approach-to-relational-reasoning)
