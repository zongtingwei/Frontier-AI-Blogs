# OpenAI Privacy Filter Model Card: Bidirectional PII Detection and Redaction

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/841e379b593cbb08e13cbce8b242b85261cfbbe13953dd45c9828d3eda9a5c96.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-04-22

OpenAI Privacy Filter converts an autoregressively pretrained checkpoint into a token classifier with bidirectional banded attention, using supervised loss to learn eight privacy categories and BIOES boundaries before constrained Viterbi decoding produces contiguous spans; it has 1.5 billion total parameters, 50 million active parameters, a 128,000-token context, and an adjustable precision–recall operating point, and trains on public and internally generated synthetic data with missing annotations supplied by GPT-5-family models under two prompting and reasoning configurations. On PII-Masking-300k, baseline and corrected-data token F1 scores were 0.960 and 0.974; on CredData, secret token F1 was 0.842 and 0.844 with recall of 0.965 in both cases, but span F1 was only 0.617 and 0.624, indicating weaker exact boundary matching; on SPY domain data, token F1 rose from 0.545 without fine-tuning to 0.962 after fine-tuning on the 10% training split. Stress tests found substantial effects from category-cue placement, language, and adversarial formatting, with one-hop inference recall for distant aliases declining as cue distance increased.

## Practical use

The report helps assess a small model's suitability for cleaning text before ingestion, preparing training corpora, redacting logs, and detecting credentials in code. It also provides benchmarks for domain fine-tuning, decoding-threshold calibration, and human-review workflows.

## Evidence and limitations

The report provides no guarantee of anonymization, compliance, or security: corrected metrics partly rely on rules, GPT-5.4 adjudication, and manual checks of 100 snippets, without correcting dataset false positives corresponding to model misses, while several stress tests use synthetic data that cannot represent all real-world distributions. Non-English text, non-Latin scripts, out-of-distribution names, and novel credentials may be missed or over-redacted, so high-risk uses still require in-domain validation and human review.

[Source](https://cdn.openai.com/pdf/c66281ed-b638-456a-8ce1-97e9f5264a90/OpenAI-Privacy-Filter-Model-Card.pdf)
