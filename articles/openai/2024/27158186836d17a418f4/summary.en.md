---
article_id: 27158186836d17a418f4
source_content_hash: 81d8e0913fef320d753e4f4cccd4786bb0bb04b30f0415dc058660ca1b2d9565
source_summary_hash: 66a4605122f1c073a492af6b84d555cdd1c6173f171a90243a58a2b2631fb807
generated_at: '2026-12-13T13:06:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'SimpleQA, which contains 4,326 short, fact-seeking ques-

  tions'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:05+00:00'
  input_hash: 6c568c4d6ed77bc9e952a473b5a474c833438e61d4b091f1f5b368f16bb8fbd5
---

# SimpleQA: OpenAI's benchmark for measuring short-form factuality in large language models

This technical report introduces SimpleQA, a benchmark of 4,326 short fact-seeking questions for evaluating whether models answer brief factual questions correctly and whether they 'know what they know.' Questions were adversarially collected by AI trainers against GPT-4 responses, requiring a single, uncontested, time-invariant answer, retained only when two trainers independently agreed; a prompted ChatGPT classifier grades answers as correct, incorrect, or not attempted, and spot-checking on 1,000 questions estimated a benchmark error rate of about 3%. Results show larger models are more accurate: OpenAI o1-preview scored highest with 42.7% correct (F-score 44.8), GPT-4o 38.2%, with both GPT-4o and Claude below 50%; Claude models abstain more, e.g., Claude-3.5-Sonnet scored 28.9% correct with a 35.0% abstention rate. Calibration was measured two ways—self-reported confidence and answer frequency over 100 repetitions of the same question—finding larger models (like o1-preview) better calibrated, though self-reported confidence generally exceeds actual accuracy.

## Practical use

Useful for evaluating model accuracy and abstention behavior on short factual questions and measuring confidence calibration. The report provides question design criteria, grading prompt templates, and formulas for F-score and penalized metrics, enabling researchers to reproduce the evaluation or build similar benchmarks.

## Evidence and limitations

It covers only short factual questions with single verifiable answers, so generalization to factuality in long-form responses remains an open question; questions must be answerable as of December 31, 2023, so new knowledge is excluded. Grading relies on a ChatGPT classifier without formal study (a 300-sample manual check found only 2 discrepancies), reference answers have an estimated ~3% error rate, and grading prompts include specific leniency rules for numbers and name spellings, making results sensitive to those settings.

[Source](https://arxiv.org/pdf/2411.04368)
