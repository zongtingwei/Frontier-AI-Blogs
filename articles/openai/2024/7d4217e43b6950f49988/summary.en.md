---
article_id: 7d4217e43b6950f49988
source_content_hash: ccd3dd2b0703733638810152101cb6ba6734b90238c51d556255e7f581f76437
source_summary_hash: 17d1f771714a8778d79055d98acd72b106cc0053b56044f62595f8ca12acbc97
generated_at: '2026-11-13T10:50:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our method achieves half of the performance boost seen when optimizing
  only for answer correctness
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: 15ab61870ae90ee612c0b31f8eca765a5b12c1e73e916809b6d1032fa908155b
---

# Prover-Verifier Games improve legibility of language model outputs

The research trains a strong model to produce math solutions that a weak model can easily verify, alternately training the verifier and provers that respectively aim for correct solutions and convincing-but-wrong ones. The official report says optimizing only for answer correctness nearly doubled errors by time-pressed human reviewers, while game training preserved human verifiability while achieving about half the performance gain of the correctness-only approach. The result suggests solution accuracy and human checkability should be optimized together.

## Practical use

A reference for scalable oversight: incorporate weak-verifier judgments and adversarially wrong examples into training, and separately measure human verification performance.

## Evidence and limitations

The experiments involve only one grade-school math dataset and still rely on ground-truth labels; results do not directly generalize to complex open-ended tasks and do not prove the accuracy-vs-legibility trade-off is eliminated.

[Source](https://openai.com/index/prover-verifier-games-improve-legibility)
