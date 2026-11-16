---
article_id: dbc0b5b66b84ef122446
source_content_hash: 370e345a9b8373a64f7a2c362b8e9a616afc12e395ea4886f729bb960c3cd0f1
source_summary_hash: 4cc53b302ddcbdeba3847ae085e47776ace2646054b8a38b147ca2a4ab7fd3fa
generated_at: '2026-11-16T11:12:09+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: a generalised machine learning architecture called Graph Neural Networks
  that allows us
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:09+00:00'
  input_hash: 40ad65482918d37c600c4e8ffd62f973149a41483a9c45ecf047bee46eb40315
---

# Improving Google Maps ETA Prediction with Graph Neural Networks

The blog explains that DeepMind and Google Maps grouped adjacent road segments into Supersegments, represented segments as nodes and consecutive or intersection connections as edges, and used one Graph Neural Network to process road subgraphs of varying sizes for spatiotemporal reasoning. The organizations report up to 50% improvements in real-time ETA accuracy in cities including Berlin and Jakarta, and error reductions sometimes exceeding 50% in Taichung; production work also used MetaGradients to adapt the learning rate and a multi-loss objective to improve generalization.

## Practical use

It offers a scalable graph-based approach to traffic prediction and documents engineering issues involving variable-length graphs, message passing, training instability, multiple objectives, and production deployment.

## Evidence and limitations

The improvements are self-reported by the partners, without a complete dataset, comparative experiments, or city-by-city results in the blog; using MetaGradient to vary the multi-component loss during training remained an early exploration, not a demonstrated deployed gain.

[Source](https://deepmind.google/blog/traffic-prediction-with-advanced-graph-neural-networks)
