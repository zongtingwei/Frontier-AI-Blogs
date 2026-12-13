---
article_id: 97b257fa17e978651897
source_content_hash: 5dc0c05d3459dc69230ddfb19eb195f6db1925cb6f90dc54498c92af100f1e23
source_summary_hash: 22938d29bf600af66318939d712470c5f86f77a9c48918c723cc508f60a03251
generated_at: '2026-12-13T12:42:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we applied a technique to extract the patterns the model uses to represent
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:26+00:00'
  input_hash: b79f93a4d873d3e8d39a5c9d505b1072beaa2b797bca401e4851a465eee54470
---

# Persona vectors: Monitoring and controlling character traits in language models

Anthropic extracts activation patterns called persona vectors representing traits like 'evil', sycophancy, and hallucination from model neural network activations, obtained by comparing activations when the model does and does not exhibit a trait, and validated causally via steering injection. Demonstrated on Qwen 2.5-7B-Instruct and Llama-3.1-8B-Instruct with three applications: monitoring persona drift in deployment or training, preventive steering during training to stop undesirable traits from forming (with almost no MMLU score drop), and flagging training data that induces bad traits, including samples in LMSYS-Chat-1M that both humans and an LLM judge struggled to detect.

## Practical use

Useful for understanding the internal mechanisms of model persona change, and for developers seeking methods to monitor character drift in conversations or training, filter problematic training data, and prevent undesirable traits during training.

## Evidence and limitations

Experiments are research-stage validation based on two open-source models, self-built datasets, and LMSYS-Chat-1M. Retroactive steering reduces model intelligence, and the long-term and cross-model effects of preventive steering are not shown in the blog.

[Source](https://www.anthropic.com/research/persona-vectors)
