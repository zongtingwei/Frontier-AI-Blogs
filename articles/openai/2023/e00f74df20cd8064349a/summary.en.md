---
article_id: e00f74df20cd8064349a
source_content_hash: 056d5d4de1cea5aadc41e26f45fd018ddeabb03df64eef0eeacfffa40a907700
source_summary_hash: 84103cf7e9e31cf27a225b493418f3a108089f087e2f9d0685963b3578589b35
generated_at: '2026-11-13T15:28:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: GPT-4 exhibits human-level performance on various professional and
  academic benchmarks, including passing a simulated
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 6c9c1d874b494dd482eaf2c5915fae6e7e01cce2abfe213a79b07b623fbb5d81
---

# GPT-4 Technical Report

GPT-4 is a large Transformer-based multimodal model that accepts images and text, generates text, and undergoes RLHF alignment after pretraining; the report emphasizes predictable scaling, with power laws fitted to smaller models trained using no more than 1/1,000 to 1/10,000 of GPT-4’s compute accurately predicting final loss and HumanEval-subset pass rates. Reported performance includes roughly the top 10% on a simulated Uniform Bar Exam versus GPT-3.5’s bottom 10%, MMLU 86.4% and performance above the English-language state of the art in 24 of 26 languages, HumanEval 67.0%, and GSM-8K 92.0% with some training-set inclusion; safety results include an 82% reduction in responses to disallowed-content requests versus GPT-3.5, a 29% improvement in compliance with sensitive requests, and 0.73% toxic output on RealToxicityPrompts. The report details expert red teaming, a rule-based reward model (RBRM) safety pipeline, contamination checks suggesting little effect on most exams, and System Card risk assessments, while acknowledging hallucinations, poorer calibration after RLHF, a knowledge cutoff around September 2021, and nondisclosure of architecture, model size, and training details for competitive and safety reasons.

## Practical use

The report gives concrete methods and numerical results for GPT-4’s historical capability evaluations, including simulated exams, contamination checks, and benchmark comparisons, as well as extrapolation of loss and capabilities through predictable scaling. Its RBRM pipeline, expert red teaming, and System Card risk analysis can inform large-model evaluation and safety-report design.

## Evidence and limitations

Results are self-reported by OpenAI without architecture, parameter count, training-data, or compute details, and inclusion of part of the GSM-8K training set in pretraining places that score between genuine few-shot transfer and benchmark-specific tuning. Evaluations concern a particular model snapshot, some exams had contamination—including 100% for GRE Writing and AP English essays—calibration declined substantially after RLHF, and jailbreak mitigations could still be bypassed.

[Source](https://arxiv.org/pdf/2303.08774)
