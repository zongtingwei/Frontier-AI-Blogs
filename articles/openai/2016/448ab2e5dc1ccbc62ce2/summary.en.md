---
article_id: 448ab2e5dc1ccbc62ce2
source_content_hash: e72e7aec935b70369445083b713203e4a486ae30a8b8973fce8d6c231e27dfbf
source_summary_hash: 35f2b59e17ef2bf47cab95cefebcc9524762ca49611daf9940394389974204c3
generated_at: '2026-11-13T10:56:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We propose to use Annealed Importance Sampling for evaluating log-likelihoods
  for decoder-based models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:17+00:00'
  input_hash: a192ada7cff698465c1d6bf27db447d6b4d2ff6283a36d3efe9b95711d5a0735
---

# On the quantitative analysis of decoder-based generative models

Models like VAEs and GANs can produce realistic samples, but their log-likelihoods are hard to estimate, so judging them by sample appearance alone can be misleading. The authors propose using Annealed Importance Sampling to evaluate log-likelihoods of decoder-based models, and validate the estimates with a bidirectional Monte Carlo method. They then analyze model performance, the effectiveness of existing estimators, the degree of overfitting, and whether important modes of the data distribution are missed, and provide code for evaluation.

## Practical use

Offers a quantitative approach to evaluating generative models beyond visual sample inspection, helping researchers distinguish between generation quality, reliability of probability estimates, and coverage of the data distribution.

## Evidence and limitations

Only the abstract is available, without specific model comparison results, estimation errors, or computational costs, so no conclusion can be drawn about whether any class of generative models is generally better.

[Source](https://openai.com/index/on-the-quantitative-analysis-of-decoder-based-generative-models)
