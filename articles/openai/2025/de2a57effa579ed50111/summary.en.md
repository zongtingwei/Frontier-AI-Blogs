---
article_id: de2a57effa579ed50111
source_content_hash: f11c245f7d0357b9b1571172fe58fd6b0917adb3e5377f50b19e0c7b0fe01ccc
source_summary_hash: 4e931a1ff03674ffb8f515e4b6dc34567988beb56cf025868e562ceef58b84dc
generated_at: '2026-11-13T15:26:45+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: language models are optimized to be good test-takers, and guessing
  when uncertain improves test performance
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:35:34+00:00'
  input_hash: a7feadce021928915465ccb12da6bec510468fac6a20fa6f2eb04d934d4647ac
---

# Why Language Models Hallucinate: Statistical Roots in Pretraining and Evaluation Incentives

This September 4, 2025 report by Kalai, Nachum, Vempala and Zhang of OpenAI and Georgia Tech (arXiv:2509.04664) analyzes hallucination through computational learning theory, reducing generation errors to an Is-It-Valid (IIV) binary-classification problem and proving a generation-error rate of approximately twice the IIV misclassification rate or higher, with cross-entropy pretraining inevitably producing errors in calibrated models even when training data are entirely correct. For arbitrary facts with no learnable patterns, such as birthdays, it derives a hallucination-rate lower bound close to the proportion of facts appearing only once in training data—the singleton rate—generalizing and strengthening Kalai and Vempala's 2024 Good–Turing missing-mass bound, and also examines weak models such as trigrams and character counters, distribution shift, garbage in, garbage out (GIGO) and computational intractability. Using a student-exam analogy for post-training, the authors argue that binary 0–1 scoring makes guessing strictly preferable to saying “I don't know,” perpetuating hallucination like an infectious disease—among ten evaluations, including GPQA, MMLU-Pro, IFEval, BBH, MATH, MuSR, SWE-bench and HLE, only WildBench gives partial credit for abstention—and propose explicitly stating a confidence threshold t in existing benchmark instructions, awarding 1 for a correct answer, deducting t/(1−t) for an incorrect answer and awarding 0 for IDK so that abstention is optimal below t, defining auditable behavioral calibration.

## Practical use

The report helps evaluation designers understand hallucination as a consequence of statistical pressures during pretraining and incentives from binary scoring. Its explicit confidence-threshold scheme, with examples such as t=0.5, 0.75 or 0.9, can be applied to existing benchmarks to reward expressions of uncertainty instead of blind guessing.

## Evidence and limitations

The findings are mainly theoretical and analytical, assuming error-free training data and a unique format for expressing facts, so real error rates may be higher; scoring changes also require leaderboard adoption, making implementation a sociotechnical issue. Behavioral examples, including DeepSeek-V3 birthday and counting errors, come from tests of specific models in May 2025 and are not universal, while confidence-threshold choices are somewhat arbitrary and may not correspond to real application risks.

[Source](https://arxiv.org/pdf/2509.04664)
