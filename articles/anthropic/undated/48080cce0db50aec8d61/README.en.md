# Claude 2 System Card: Safety, Alignment, and Capability Evaluations

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/48cda59721bd7dbda8a5de1c8e498253ebad52214bb3661f68dbef3f490eb66b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  July 2023

The report describes Claude 2, released by Anthropic in July 2023, as a transformer model trained through unsupervised learning, RLHF, and Constitutional AI with supervised and RL stages, using data through early 2023 of which approximately 10% was non-English. Human-preference Elo evaluations rate Claude 2 above Claude 1.3 in helpfulness and honesty with similar harmlessness, BBQ shows less bias than Claude 1, and TruthfulQA and the 438-question HHH evaluation show improvements; among 328 held-out prompts including jailbreaks, only one had approximately half its sampled responses judged harmful, and a safety audit with the Alignment Research Center (ARC) found no dangerous capabilities such as autonomous replication, although the report acknowledges persistent fabrication, bias, and jailbreak vulnerability. Reported capabilities include a 200K-token context window, with 100K supported at release, translation across 43 languages on Flores 200, 71.2% on Codex HumanEval, 88.0% on GSM8k, and 78.5% on MMLU, alongside GRE verbal 165 at approximately the 95th percentile and quantitative 154 at approximately the 42nd percentile, MBE 76.5%, and USMLE Step scores of 68.9%, 63.3%, and 67.2%.

## Practical use

The report documents Claude 2's capabilities at the time through benchmark scores and shot settings, approximate language-by-language translation performance, and alignment and red-teaming procedures. It provides a basis for assessing suitability for coding, long-document processing with roughly 4,000 tokens of coherent output, and structured-data conversion involving JSON, XML, and YAML.

## Evidence and limitations

These are Anthropic-reported results, with crowdsourced human-feedback evaluations that the report says cannot fully represent real use, some harmfulness judgments relying on automated preference models, BLEU serving only as a rough translation-quality measure, and proprietary training-data details remaining incompletely disclosed. USMLE evaluation excludes image questions and uses transcribed tables, while MBE and GRE results come from official practice questions rather than formal examinations; standardized-test scores do not establish professional, clinical, or legal competence.

[Source](https://www-cdn.anthropic.com/bd2a28d2535bfb0494cc8e2a3bf135d2e7523226/Model-Card-Claude-2.pdf)
