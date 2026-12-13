---
article_id: 5e4f29b9b8d279315e72
source_content_hash: 1f952cb7b84e64c6bf442d7ee89d13f47638e85c3f63ba440e9ef004d02e8ff1
source_summary_hash: 963a6e8ff83d97a10ee060b5358816591572c75f8d01c37e5237b2c19eb9391a
generated_at: '2026-12-13T12:42:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Drawing on statistical theory and the experiment design literature,
  the paper makes a number of recommendations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:29+00:00'
  input_hash: 89a7b70bb3d48398ff48f0192d749b7f9e027a7307813ef03fc11a8fe4fe8eb2
---

# A statistical approach to model evaluations

Anthropic released the paper "Adding Error Bars to Evals," addressing whether benchmark score differences between two models are real, with five statistical recommendations: report the standard error of the mean via the central limit theorem, use clustered standard errors for correlated questions, reduce within-question variance through repeated sampling or next-token probabilities, use paired-difference analysis instead of two-sample tests, and use power analysis to determine the required number of questions. The blog notes that ignoring question clustering can underestimate standard errors by more than threefold, and that question-level score correlations between frontier models reach 0.3 to 0.7, making paired analysis a "free" variance-reduction technique.

## Practical use

Offers AI researchers a directly applicable reporting standard for evaluations: computing confidence intervals, choosing the correct standard error formula, and judging whether the number of evaluation questions is sufficient to detect expected differences; it can also be used to assess the design size of new evaluations.

## Evidence and limitations

The recommendations rest on statistical theory and the paper's example analyses and apply to question-averaged scoring evaluations; the blog gives no concrete model evaluation numbers, and practice requires adapting methods to the evaluation's structure, such as how questions are clustered.

[Source](https://www.anthropic.com/research/statistical-approach-to-model-evals)
