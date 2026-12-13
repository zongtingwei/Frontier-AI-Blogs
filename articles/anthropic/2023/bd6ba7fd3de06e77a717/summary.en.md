---
article_id: bd6ba7fd3de06e77a717
source_content_hash: c75498c0fc9632a32a2c829b32cdbd78c735420e9b646985a39454539e3bac6f
source_summary_hash: ccbb5c6c497db546eb079b908f35e48dcd89548a509387740c7b369f1240eaf4
generated_at: '2026-12-13T12:42:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: letting us scale up influence functions to large language models with
  up to 52 billion parameters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:24+00:00'
  input_hash: cf697fe7a824ee2083ac92d4ec24c10b874c3bc5c1d99dfa5ebbb858b1514b5a
---

# Tracing model outputs to the training data

The post covers Anthropic's paper 'Studying Large Language Model Generalization with Influence Functions,' which extends influence functions to language models up to 52 billion parameters to identify the training sequences most influential on a given output. Generalization patterns grow more abstract with scale: an 810M-parameter model's influential sequences mostly share surface token similarity, while the 52B model shows topic-level links (e.g., AI survival instinct, cross-lingual influence). Influence follows a power-law distribution but is fairly diffuse, suggesting outputs are not token-by-token recitation of training examples; influence is roughly uniform across layers, though specific queries tend to localize to lower layers (wording) and middle layers (abstract topics).

## Practical use

Useful for understanding which training data drives model outputs, judging whether generalization is memorization or abstract representation, and as a methodological reference for combining top-down influence analysis with mechanistic interpretability (locating neurons and circuits).

## Evidence and limitations

The paper targets pretrained models; extension to fine-tuning settings like supervised learning and RLHF remains unexplored, and influence functions are counterfactual approximations rather than exact measures. Conclusions rest on specific 810M–52B models and a small number of query examples, with cross-lingual experiments covering only Korean and Turkish translation cases.

[Source](https://www.anthropic.com/research/influence-functions)
