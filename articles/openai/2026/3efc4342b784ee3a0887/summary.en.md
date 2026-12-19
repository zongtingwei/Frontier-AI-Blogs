---
article_id: 3efc4342b784ee3a0887
source_content_hash: f6da770708c5ecbc57d051e76f104af384acf90bf6db7009aed87f9d88c8f29f
source_summary_hash: ac16dcfd72837e251dc70cd0f989fcfbc3151d9a7f99b9ef16a71be202fcd624
generated_at: '2026-12-19T06:35:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieves an F1 score of 96% (94.04% precision and 98.04% recall)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:20+00:00'
  input_hash: 4c05c0ff1f6763bc6fb69e4e17bd99116a2e2b388065e1095e6728cf313d195c
---

# Introducing OpenAI Privacy Filter

OpenAI introduced Privacy Filter, an open-weight model for detecting and masking personally identifiable information (PII) in text that runs locally and tags long inputs in a single forward pass. It uses a bidirectional token classification architecture with 1.5B total parameters (50M activated), supports up to 128,000-token contexts, and predicts masking spans across eight categories such as private_person, private_email, account_number, and secret using BIOES decoding. Officially reported F1 is 96% on the PII-Masking-300k benchmark (97.43% after correcting labeling issues), and light fine-tuning raises domain-adaptation F1 from 54% to 96%.

## Practical use

Developers can run or fine-tune the model in their own environments and embed it in training, indexing, logging, and review pipelines to mask emails, phone numbers, account numbers, passwords, and API keys without sending data to a server.

## Evidence and limitations

OpenAI explicitly states the model is not an anonymization tool, compliance certification, or substitute for policy review in high-risk settings; performance may vary by language, script, naming conventions, and out-of-distribution domains, and short texts may see missed detections or over-masking. Benchmark scores are officially self-reported, and highly sensitive domains like legal, medical, and financial data still require human review and in-domain evaluation and fine-tuning.

[Source](https://openai.com/index/introducing-openai-privacy-filter)
