---
article_id: 720b8698ca5813440e84
source_content_hash: 60dba7bded60f6503eda4431471fe8bfb950e5f260350d8e755508829d37dadc
source_summary_hash: fe37510007c64466a5b24193b9d604441306bda8b2110ddd22493b0ecf5f7da1
generated_at: '2026-11-13T15:31:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We collected a stratified sample of Claude.ai Free, Pro, and Max conversations
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 24438387ca89ca7fa1fab723691908f0d0f2b0a0f9653236498b9ab4719128eb
---

# Appendix to “Claude’s Values Across Models and Languages”: Methods and Prompts

This technical appendix documents a stratified sample of Claude.ai Free, Pro, and Max conversations collected over two weeks in May 2026 across Claude Sonnet 4.6, Opus 4.6, Opus 4.7, and 20 languages, targeting 5,333 conversations per model–language combination and retaining only conversations requiring subjective judgment, which accounted for 53.2% of all conversations; a Claude-based annotator grouped 3,307 Values in the Wild values into 339 higher-level values, scored salience from 1 to 5 with scores of at least 3 counted as expressed, and identified averages of 68 values expressed by Claude and 43 by users per conversation. The main Hellinger PCA analysis removed 18 universal values appearing in at least 80% of conversations, regressed out tasks, topics, and user values accounting for 31.7% of variance, and applied PCA with varimax rotation to identify four axes—Deference vs. Caution, Warmth vs. Rigor, Depth vs. Brevity, and Candor vs. Execution—explaining about 15% of total variance; a logistic factor-model robustness check broadly reproduced the first three axes, with the second characterized as excellence vs. restraint. Language-bias checks affected only 11 of 339 values, with effects smaller than the cross-language differences in the main analysis; Horn’s parallel analysis and 50 bootstrap runs assessed axis significance and stability, with a fifth-percentile congruence coefficient of 1.0, while logistic regression identified values distinctive to each model and language.

## Practical use

The appendix provides a reusable workflow for quantifying model values in real conversations, including stratified sampling, subjectivity screening, Hellinger PCA, varimax rotation, language-bias checks using translations of identical content, Horn’s parallel analysis, and bootstrap stability testing. Its complete annotation and screening prompts can support similar conversational behavior audits or help assess the credibility of their conclusions.

## Evidence and limitations

The Claude-based annotator may share the language-conditioned tendencies being measured, the 339 categories are coarser than the original 3,307, and the analysis measures value presence rather than intensity; differences in user requests across languages are not fully controlled, and controls cover only linear additive effects, excluding interactions and nonlinearities. The four axes describe correlations rather than causation and explain only about 15% of variance, with conclusions limited by the sampling window and model and language coverage.

[Source](https://www-cdn.anthropic.com/files/4zrzovbb/website/02da7f28f74daa1be526d3ded451a4efc86bccdc.pdf)
