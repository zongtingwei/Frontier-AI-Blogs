---
article_id: d58703e87ddb8978e609
source_content_hash: eaf11e78aa2e3fc84e466dcc4be60d0592d4892fce0648e974b83a47fbe3ea3b
source_summary_hash: 6899ac9dbb2a7175fa7e9feec26d5ada0dd0ca1673aa5b66f72a5f119bc51cf4
generated_at: '2026-12-23T01:40:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we use them to find 16 million features in GPT‑4
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:46+00:00'
  input_hash: 449f1d74d2e981e21649e2f3b17d3ea81bcc8fefa36da582d1b88723c461365a
---

# Extracting concepts from GPT-4

OpenAI improved sparse autoencoder methods that decompose a language model's dense neural activations into sparse "features," training autoencoders of various sizes on GPT-2 small and GPT-4, with 16 million features extracted from GPT-4. Some features can be manually interpreted by examining the documents where they activate. The team reports the new method scales smoothly and predictably and outperforms prior techniques, and they released a paper, code, and a feature visualization tool.

## Practical use

Readers can access the official paper, open-source code, and feature visualization pages to learn the training recipe for large-scale sparse autoencoders, feature quality evaluation metrics, and browse real examples of GPT-2 and GPT-4 features.

## Evidence and limitations

Many features remain hard to interpret, with some showing no clear pattern or spurious activations, and there is no method to validate interpretations; after autoencoder reconstruction, GPT-4 performs roughly like a model trained with 10x less compute, and not all behavior is covered. The team says fully covering frontier model concepts may require scaling to billions or trillions of features, and features are only one step toward explaining models—their downstream use mechanisms still need research.

[Source](https://openai.com/index/extracting-concepts-from-gpt-4)
