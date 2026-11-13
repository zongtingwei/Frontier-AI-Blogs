---
article_id: 48080cce0db50aec8d61
source_content_hash: 5b3e3833a737c8dd54207760eb84ecd2528210a6a8f2e0623c137d5a6e7267e0
source_summary_hash: d3c9fbb64bdc90e6e71962c52f9a805c2a0e6b5097f86cd035c15f9178f68904
generated_at: '2026-11-13T15:31:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Claude 2 was developed by Anthropic and released in July 2023.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 98e10a81f147bfc0cdd8bbbc1b7dad21e2257da49df267aeab4ba0c89cfc2a5a
---

# Claude 2 System Card: Safety, Alignment, and Capability Evaluations

The report describes Claude 2, released by Anthropic in July 2023, as a transformer model trained through unsupervised learning, RLHF, and Constitutional AI with supervised and RL stages, using data through early 2023 of which approximately 10% was non-English. Human-preference Elo evaluations rate Claude 2 above Claude 1.3 in helpfulness and honesty with similar harmlessness, BBQ shows less bias than Claude 1, and TruthfulQA and the 438-question HHH evaluation show improvements; among 328 held-out prompts including jailbreaks, only one had approximately half its sampled responses judged harmful, and a safety audit with the Alignment Research Center (ARC) found no dangerous capabilities such as autonomous replication, although the report acknowledges persistent fabrication, bias, and jailbreak vulnerability. Reported capabilities include a 200K-token context window, with 100K supported at release, translation across 43 languages on Flores 200, 71.2% on Codex HumanEval, 88.0% on GSM8k, and 78.5% on MMLU, alongside GRE verbal 165 at approximately the 95th percentile and quantitative 154 at approximately the 42nd percentile, MBE 76.5%, and USMLE Step scores of 68.9%, 63.3%, and 67.2%.

## Practical use

The report documents Claude 2's capabilities at the time through benchmark scores and shot settings, approximate language-by-language translation performance, and alignment and red-teaming procedures. It provides a basis for assessing suitability for coding, long-document processing with roughly 4,000 tokens of coherent output, and structured-data conversion involving JSON, XML, and YAML.

## Evidence and limitations

These are Anthropic-reported results, with crowdsourced human-feedback evaluations that the report says cannot fully represent real use, some harmfulness judgments relying on automated preference models, BLEU serving only as a rough translation-quality measure, and proprietary training-data details remaining incompletely disclosed. USMLE evaluation excludes image questions and uses transcribed tables, while MBE and GRE results come from official practice questions rather than formal examinations; standardized-test scores do not establish professional, clinical, or legal competence.

[Source](https://www-cdn.anthropic.com/bd2a28d2535bfb0494cc8e2a3bf135d2e7523226/Model-Card-Claude-2.pdf)
