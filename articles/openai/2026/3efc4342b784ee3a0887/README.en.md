# Introducing OpenAI Privacy Filter

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-22

OpenAI introduced Privacy Filter, an open-weight model for detecting and masking personally identifiable information (PII) in text that runs locally and tags long inputs in a single forward pass. It uses a bidirectional token classification architecture with 1.5B total parameters (50M activated), supports up to 128,000-token contexts, and predicts masking spans across eight categories such as private_person, private_email, account_number, and secret using BIOES decoding. Officially reported F1 is 96% on the PII-Masking-300k benchmark (97.43% after correcting labeling issues), and light fine-tuning raises domain-adaptation F1 from 54% to 96%.

## Practical use

Developers can run or fine-tune the model in their own environments and embed it in training, indexing, logging, and review pipelines to mask emails, phone numbers, account numbers, passwords, and API keys without sending data to a server.

## Evidence and limitations

OpenAI explicitly states the model is not an anonymization tool, compliance certification, or substitute for policy review in high-risk settings; performance may vary by language, script, naming conventions, and out-of-distribution domains, and short texts may see missed detections or over-masking. Benchmark scores are officially self-reported, and highly sensitive domains like legal, medical, and financial data still require human review and in-domain evaluation and fine-tuning.

[Source](https://openai.com/index/introducing-openai-privacy-filter)
