---
article_id: 8a424d75a52656da5062
source_content_hash: d5aeaa84401d38c3e30f9c96c0711c5637636a25040c0ee95aa5826c48d5a7fb
source_summary_hash: 1ab7bf7b4d71292af0e6e2ecb11812feb029cae62532ba565a7a7fb77a71b81a
generated_at: '2026-11-13T10:42:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: AI agents can thus provide a distribution of plausible models, rather
  than a single best fit
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:22+00:00'
  input_hash: fc51ff5bb5a6813498df5610538c1db3cc9a129dca1e192c837a7f0b8c762347
---

# Teaching AI to build scientific models

Using the Hodgkin–Huxley neuron model as an example, the article breaks scientific modeling into building, constraining parameters, and explaining, stressing that fitting data is not the same as understanding mechanisms. It describes using simulation-based inference to obtain parameter distributions and an approach where LLM agents generate, test, and revise candidate models, advocating keeping a set of models compatible with the data. Comparing these models' shared features, disagreements, and rejected alternatives helps identify evidence-supported mechanisms, express uncertainty, and point to follow-up experiments.

## Practical use

Provides a reference for scientific modeling workflows: simultaneously recording parameter uncertainty, alternative models, and exclusion rationale, and using disagreements between model predictions to design more discriminating experiments.

## Evidence and limitations

The article mainly discusses methods and research directions; automatic model-building systems have mostly been used to rediscover known models, evidence on problems with unknown answers remains thin, and there is no clear unified metric for scientific understanding.

[Source](https://www.anthropic.com/research/teaching-ai-to-build-scientific-models)
