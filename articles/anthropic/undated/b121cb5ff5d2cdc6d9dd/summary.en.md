---
article_id: b121cb5ff5d2cdc6d9dd
source_content_hash: e79005a6571617271314c20f8db613f1689fe3540d724b77008d35105e8e8ca0
source_summary_hash: a332c50c953a4602c6949c6a093149c1ab0b30dc0aa8ef95a362199265e6dc61
generated_at: '2026-11-13T15:30:07+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we estimate the accuracy of experienced AI safety researchers on our
  dataset at 77%
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 2272c5c49dbcc106927a6ff8776f5652bf0b7ef97c12a5badc509072415ca67e
---

# TASTE: A Technical Report on Evaluating AI Models' Ability to Judge AI Safety Research Proposals

The report introduces TASTE, The AI Safety Taste Evaluation, which it describes as the first benchmark of models' ability to assess AI safety research proposals: a Claude Opus 4.6-based scaffold used 93 human proposals from the Anthropic Fellows Program to generate 45 motivation prompts and 135 model proposals; 10 AI safety researchers from MATS and Constellation, with six months to four years of experience, independently assigned 1–5 scores on three axes and preference rankings, discussed proposals in pairs, revised judgments, and reported confidence; filtering for strong confidence, post-discussion score gaps of at least two points, and at most 10 appearances per proposal retained 92 preference pairs covering 50 proposals. Expert agreement estimated from held-out researchers' implicit preferences was 77%, compared with roughly 41–60% for most frontier models, with Fable 5 highest at 60% under maximum reasoning compute and most others near chance; discussion and confidence filtering increased label agreement with held-out researchers from 53% to 68%. Fable 5 was the only model to improve substantially with test-time compute in both evaluation settings, rising from 48% at low compute to 60% at the maximum, while failure modes included position bias and excessive attention to prompts, with hiding prompts improving performance on within-prompt pairs by an average of 17 percentage points.

## Practical use

TASTE can serve as a held-out evaluation of model judgment on AI safety research tasks that are difficult to verify, and its confidence annotation, paired discussion, and filtering by score gaps and domain expertise can inform expert-preference collection for other ambiguous tasks. Its analysis of disagreement, including the finding that 23% arose from different experience-based priors, can help improve the signal in human annotation workflows.

## Evidence and limitations

The benchmark contains only 92 pairs covering 50 proposals, with few, nonindependent data points and limited information from ablations, while its 10 annotators may not represent the broader research community. The 77% expert-agreement figure is an estimate based on held-out score comparisons that the report considers potentially low, and model results reflect evaluations at the time of the report using subjective preferences as a proxy, rather than objective validation of proposals' actual research value.

[Source](https://www-cdn.anthropic.com/files/4zrzovbb/website/dd5feddcb3b7d20aadda6af4093ac1fb0c9d419e.pdf)
