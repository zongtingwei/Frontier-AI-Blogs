---
article_id: 227c865a2154436efcc7
source_content_hash: b21e44f76f9af25d2318584a7241a371b664ee27a15be67b08de2f5a43026aa0
source_summary_hash: 74b5ed4751f18c99ad5b05858c3f3c22956cc4b9805731b141def492dfdca543
generated_at: '2026-11-13T15:28:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We report the development of GPT-4, a large-scale, multimodal model
  which can
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 0d1d627198933037a7a8494c9c454c38748f98c435824f3f24647c561ec1e809
---

# GPT-4 Technical Report: Capability Evaluations, Predictable Scaling, and Safety Analysis

GPT-4 is a large multimodal Transformer that accepts image and text inputs and produces text, pretrained for next-token prediction and fine-tuned with RLHF; the report withholds architecture, parameter count, training compute, and data-construction details, but describes accurately predicting final loss and HumanEval-subset pass rates using scaling laws fitted to smaller models trained with 1,000–10,000 times less compute. Without exam-specific training, GPT-4 reached human-level performance on several simulated exams, scoring about 298/400 on the Uniform Bar Exam, roughly the top 10% versus GPT-3.5’s bottom 10%, alongside MMLU 86.4% in a 5-shot setting versus 70.0%, HumanEval 67.0%, and GSM-8K 92.0%, with some GSM-8K/MATH data included in training; on translated MMLU it exceeded the existing English-language state of the art in 24 of 26 languages, and annotators preferred its responses over GPT-3.5 on 70.2% of 5,214 real user prompts. The report acknowledges hallucinations, limited context, no learning from experience, incomplete reliability, and calibration that was good after pretraining but worsened after RLHF, while reporting a 19-percentage-point reduction in hallucinations versus GPT-3.5; safety work involved more than 50 expert red-teamers, an 82% reduction in responses to disallowed-content requests, and a RealToxicityPrompts toxic-generation rate of 0.73% versus 6.48%, although jailbreaks remained possible.

## Practical use

The report is a primary source for OpenAI’s GPT-4 exam and benchmark results, scaling-law prediction methods, and safety mitigations, including rule-based reward models (RBRMs) and expert red teaming. Detailed appendices on contamination checks, exam procedures, and multilingual MMLU can inform methodological replication and evaluation design.

## Evidence and limitations

These are developer-reported results that cannot be independently verified from the disclosed information because architecture, parameter count, and training details are withheld; contamination affected some benchmarks, including approximately 21% of DROP and 25% of HumanEval, and deliberate inclusion of GSM-8K training data places performance between few-shot transfer and benchmark-specific tuning. Hallucination and safety improvements come from OpenAI’s internal evaluations, exams were simulated rather than actual sittings, and the September 2021 data cutoff and reported results do not describe later versions.

[Source](https://cdn.openai.com/papers/gpt-4.pdf)
