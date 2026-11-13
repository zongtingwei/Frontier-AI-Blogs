---
article_id: 810156873e44dc3ac30e
source_content_hash: 6bff9350b039bcfc971cd11aa0712c2ca2b8890c9ea7f4ca793efe5c3861443c
source_summary_hash: ac354cb0ddec9214900799ea4de2d43384fd6577e2f6b9d091175ec4b0e2b4b8
generated_at: '2026-11-13T15:25:08+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We find that Privacy Filter achieves strong overall performance on
  PII detection
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 2ec040f938ab7f97cb901efb220caa9fba28f5f633ec79961f811d4e4e6824f9
---

# OpenAI Privacy Filter Model Card: Bidirectional PII Detection and Redaction

OpenAI Privacy Filter converts an autoregressively pretrained checkpoint into a token classifier with bidirectional banded attention, using supervised loss to learn eight privacy categories and BIOES boundaries before constrained Viterbi decoding produces contiguous spans; it has 1.5 billion total parameters, 50 million active parameters, a 128,000-token context, and an adjustable precision–recall operating point, and trains on public and internally generated synthetic data with missing annotations supplied by GPT-5-family models under two prompting and reasoning configurations. On PII-Masking-300k, baseline and corrected-data token F1 scores were 0.960 and 0.974; on CredData, secret token F1 was 0.842 and 0.844 with recall of 0.965 in both cases, but span F1 was only 0.617 and 0.624, indicating weaker exact boundary matching; on SPY domain data, token F1 rose from 0.545 without fine-tuning to 0.962 after fine-tuning on the 10% training split. Stress tests found substantial effects from category-cue placement, language, and adversarial formatting, with one-hop inference recall for distant aliases declining as cue distance increased.

## Practical use

The report helps assess a small model's suitability for cleaning text before ingestion, preparing training corpora, redacting logs, and detecting credentials in code. It also provides benchmarks for domain fine-tuning, decoding-threshold calibration, and human-review workflows.

## Evidence and limitations

The report provides no guarantee of anonymization, compliance, or security: corrected metrics partly rely on rules, GPT-5.4 adjudication, and manual checks of 100 snippets, without correcting dataset false positives corresponding to model misses, while several stress tests use synthetic data that cannot represent all real-world distributions. Non-English text, non-Latin scripts, out-of-distribution names, and novel credentials may be missed or over-redacted, so high-risk uses still require in-domain validation and human review.

[Source](https://cdn.openai.com/pdf/c66281ed-b638-456a-8ce1-97e9f5264a90/OpenAI-Privacy-Filter-Model-Card.pdf)
