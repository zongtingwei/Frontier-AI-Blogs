---
article_id: bf0161f536fddcf23d0c
source_content_hash: 17c583edc2c08f94a9f6196ecee252dcff1ebe82722900a4ea75da4af5f1e8aa
source_summary_hash: 1b6159760e0b8d44d146c20b2650071572a59f32ee6c0a92e3fafc7c1047d771
generated_at: '2026-11-13T10:53:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we use Hutchinson's trace estimator to give a scalable unbiased estimate
  of the log-density.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:58+00:00'
  input_hash: 3a018804b94c95a64e7e8f2a27aeb2ef279822994e00303bb26eb577e337878d
---

# FFJORD: Free-form continuous dynamics for scalable reversible generative models

The work proposes FFJORD, which uses ordinary differential equations to define continuous-time invertible transformations, replacing determinant computation with the trace of the Jacobian and using Hutchinson's trace estimator for a scalable unbiased estimate of the log-density. This permits neural networks free of those structural constraints and supports single-forward-pass sampling. The authors report state-of-the-art results at the time in high-dimensional density estimation, image generation, and variational inference among exact-likelihood methods with efficient sampling.

## Practical use

Serves as an entry point for understanding continuous-time invertible generative models and for using stochastic trace estimation to reduce structural constraints on density computation.

## Evidence and limitations

The supplied content is only an abstract, with no datasets, metric values, or computational costs; the leading-results claim is limited to the comparison categories described, and an unbiased estimator does not mean individual estimates have no error.

[Source](https://openai.com/index/ffjord)
