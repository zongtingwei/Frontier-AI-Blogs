---
article_id: bd6ba7fd3de06e77a717
source_content_hash: 483954d3d7eb3c97ec4989752715afe03e484c5610d12b7d3095a20316116339
source_summary_hash: f6694c445530872a5711b4997b6713208bb7f79b50d20049002652ee4b88e560
generated_at: '2026-11-13T10:50:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Perhaps the most striking trend is that the patterns of generalization
  become more abstract with model scale.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: 3a8af9c29dbc6f0ad1805444d6f7473da0d3582138b6e156e1020cd877ac217a
---

# Tracing model outputs to the training data

The article describes using influence functions to trace model outputs back to influential training samples, scaled to 52-billion-parameter models. Comparisons across pretraining scales show that larger models' influential samples lean toward abstract thematic connections with stronger cross-lingual influence; influence typically follows a power-law distribution but is not determined by only a few samples. The study also analyzes how influence is distributed across network layers, finding that for specific queries, lower and upper layers attend more to wording while middle layers favor abstract themes.

## Practical use

Offers an analytical approach to distinguishing surface text overlap from conceptual generalization, and connects training-data attribution research with the study of internal network mechanisms.

## Evidence and limitations

The research focuses on pretraining models, with extension to fine-tuning left as future work; influence scores are approximate estimates, the observed distributions cannot prove no memorization exists in any outputs, and role-play text cannot be taken as evidence of genuine model intent.

[Source](https://www.anthropic.com/research/influence-functions)
