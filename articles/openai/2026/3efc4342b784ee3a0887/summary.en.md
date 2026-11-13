---
article_id: 3efc4342b784ee3a0887
source_content_hash: 9a55848e322390f3431cb14121daa533b671b72a049d6b0e4d34345dc2adc402
source_summary_hash: 2a3c6a50da401c05f3a2e9954c41f940d8c9d9b9befcb345a75692fa5b34537f
generated_at: '2026-11-13T10:49:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It can run locally, which means that PII can be masked or redacted
  without leaving your machine.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:08+00:00'
  input_hash: 325cb9a516be7cfe45ab3a99f1f27087caf85bfd623d31838bc11c45b5ac1d2e
---

# Introducing OpenAI Privacy Filter

The article introduces Privacy Filter, an open-weights model for locally detecting and masking personally identifiable information and secrets in text. It uses bidirectional token classification with span decoding in a single forward pass, supports eight label types and contexts up to 128,000 tokens, and is released under Apache 2.0 with domain fine-tuning support. OpenAI reports an F1 of 96% on the original PII-Masking-300k benchmark and 97.43% on a corrected-annotation version.

## Practical use

A candidate privacy-filtering component for training data, indexing, logging, and review workflows, especially for teams that want raw sensitive text to stay on their own machines.

## Evidence and limitations

It is not a complete anonymization tool or a compliance certification; the corrected benchmark arose from annotation issues found in official evaluation and must be distinguished from the original results. Missed detections or over-masking may occur across languages, domains, and ambiguous contexts, so high-sensitivity use still requires dedicated evaluation and human review.

[Source](https://openai.com/index/introducing-openai-privacy-filter)
