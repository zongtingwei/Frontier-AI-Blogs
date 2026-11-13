---
article_id: 7895ee637bd5639980e4
source_content_hash: 765a0bd1a60bd8f82c5ca447880bbb7f1ad853d7962cc72bf1e0b57f9b63c26d
source_summary_hash: 8651652f2e6a2eb3a93516431bc6f12a9d96afe028ae713cbb0c3799e75063e0
generated_at: '2026-11-13T15:25:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: trained to reason from a provided policy in order to label content
  under that policy
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 251ea6d9277e2ad9846120e02036ed2e3b4e2a40b78a1ab722bbd805fc0b2d0f
---

# Technical Report on gpt-oss-safeguard Performance and Baseline Evaluations

The report introduces gpt-oss-safeguard-120b and gpt-oss-safeguard-20b, text-only open-weight models post-trained from their corresponding gpt-oss models to reason from supplied policies and label content, with full chain-of-thought (CoT), low/medium/high reasoning effort, and structured outputs; training added no extra biological or cybersecurity data. On internal multi-policy classification requiring every label to match the gold standard exactly, 120b/20b achieved 46.3%/43.6% accuracy, above gpt-5-thinking's 43.2% and gpt-oss's 32.5%/32.1% but below the internal Safety Reasoner's 52.2%; both scored 82.9% F1 on the 2022 OpenAI moderation dataset and 79.3%/79.9% on ToxicChat, where they slightly trailed Safety Reasoner and gpt-5-thinking. Chat evaluations on MMMLU across 14 languages were broadly comparable to the base models but do not establish policy-classification ability; direct-chat safety was generally close to gpt-oss with regressions in some production scenarios and instruction-hierarchy metrics, both BBQ accuracy measures improved, and factual-question-answering hallucination results were broadly similar.

## Practical use

The report provides quantitative baselines for custom-policy content classification, choosing between 120b and 20b, and designing moderation pipelines. It also supports comparisons between general reasoning models and specialized moderation systems, while identifying deployment risks involving reasoning costs, jailbreaks, instruction hierarchy, hallucinations, and bias.

## Evidence and limitations

Results are reported by OpenAI, and the tables alone do not permit verification of internal datasets or policy details; absolute multi-policy accuracy remains modest, dedicated labeling classifiers may perform better, and reasoning time and compute constrain full-scale deployment. Multilingual, chat-safety, hallucination, and bias evaluations do not directly measure policy classification, chat is not a recommended use, unconstrained CoT may contain hallucinations, and some instruction-hierarchy results regressed for reasons that remain unclear.

[Source](https://cdn.openai.com/pdf/08b7dee4-8bc6-4955-a219-7793fb69090c/Technical_report__Research_Preview_of_gpt_oss_safeguard.pdf)
