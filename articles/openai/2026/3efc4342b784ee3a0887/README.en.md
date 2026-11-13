# Introducing OpenAI Privacy Filter

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-22

The article introduces Privacy Filter, an open-weights model for locally detecting and masking personally identifiable information and secrets in text. It uses bidirectional token classification with span decoding in a single forward pass, supports eight label types and contexts up to 128,000 tokens, and is released under Apache 2.0 with domain fine-tuning support. OpenAI reports an F1 of 96% on the original PII-Masking-300k benchmark and 97.43% on a corrected-annotation version.

## Practical use

A candidate privacy-filtering component for training data, indexing, logging, and review workflows, especially for teams that want raw sensitive text to stay on their own machines.

## Evidence and limitations

It is not a complete anonymization tool or a compliance certification; the corrected benchmark arose from annotation issues found in official evaluation and must be distinguished from the original results. Missed detections or over-masking may occur across languages, domains, and ambiguous contexts, so high-sensitivity use still requires dedicated evaluation and human review.

[Source](https://openai.com/index/introducing-openai-privacy-filter)
