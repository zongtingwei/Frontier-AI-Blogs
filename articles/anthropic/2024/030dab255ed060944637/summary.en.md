---
article_id: 030dab255ed060944637
source_content_hash: 09c0eb4b09dcd8dac5f9076bd3dc8856791235ba35913f60f8dfdc2ac3d41323
source_summary_hash: 35ad42b9337206308bcdf0a8726d6cf21dd75c92beaf281a4cae3fd8dfbdd6d8
generated_at: '2026-11-13T15:45:19+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: To demonstrate the power of activation engineering, we introduce Activation
  Addition (ActAdd).
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 7ba1110bdee6700a7141277afc5bb3b7d531913e8a9061cda2c4802b108ea870
---

# Activation Engineering: Steering Language Model Topics and Sentiment with ActAdd

Activation Addition (ActAdd) runs forward passes on two prompts expressing opposing attributes, subtracts their residual-stream activations at a chosen layer to form a steering vector, and adds a scaled version at selected sequence positions in the user input, enabling topic or sentiment control with frozen weights and no gradient optimization, although the intervention layer and strength still require selection. Experiments used GPT-2-XL to examine topic control, token probabilities, and knowledge retention, and OPT and LLaMA-3 to examine toxicity and sentiment: RealToxicityPrompts toxicity scores fell from 0.134 to 0.112 for OPT and from 0.114 to 0.108 for LLaMA-3, while LLaMA-3's target-sentiment proportion in negative-to-positive IMDb continuations rose from 0.417 to 0.669 with some loss of fluency and relevance. Wedding-topic steering barely changed non-target answer probabilities on ConceptNet, suggesting limited knowledge side effects in that setting rather than preservation of all capabilities; some steering vectors failed, effects on reasoning were untested, and the method requires reading and modifying intermediate activations rather than ordinary text-only API access.

## Practical use

ActAdd provides a controllable-generation baseline without fine-tuning for researchers with access to internal activations, supporting comparisons of topic, sentiment, and toxicity control alongside checks of non-target knowledge, fluency, and relevance. It also offers an experimental method for studying relationships between activation directions and output behavior.

## Evidence and limitations

Toxicity, sentiment, fluency, and relevance were measured mainly through APIs, classifiers, and proxy metrics rather than comprehensive human quality or safety assessments; some baselines came from prior reports with different sampling settings and fluency-scoring models, qualitative examples were selected from multiple candidates, and hyperparameter-search statistics were incomplete. The report did not directly compare ActAdd with fine-tuning, and its potential to teach new skills or defend against prompt injection remains speculative.

[Source](https://arxiv.org/pdf/2308.10248)
