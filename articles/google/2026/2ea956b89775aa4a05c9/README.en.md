# Introducing MedGemma 2: our most advanced open model for healthcare

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-03

Google has released MedGemma 2, an open-source healthcare model built on Gemma 4 and trained on an expanded body of clinical knowledge. It supports querying FHIR electronic health records, generating code for clinical score calculations, and retrieving and citing medical literature and institutional guidelines. Two versions are offered: a 26B MoE model (activating only 4B parameters at inference) and an E4B version for devices such as phones. Google says the MedGemma series has been downloaded over 10 million times with over 1,000 derivative models, citing use cases from Jacaranda Health in Tanzania and AIIMS in India.

## Practical use

Developers can learn about the model's tool-calling, record-access, and guideline-citation capabilities, choose between the 26B MoE or E4B version by deployment scenario, and obtain it via Hugging Face, Ollama, or LiteRT-LM.

## Evidence and limitations

The models require clinical supervision and local validation, and effectiveness depends on each institution's own adaptation. The application cases are institution self-reports; the post provides no clinical evaluations or efficacy data.

[Source](https://blog.google/innovation-and-ai/technology/health/medgemma-2)
