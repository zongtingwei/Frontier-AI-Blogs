---
article_id: 5e07da94d8b31c061113
source_content_hash: 1ac029b13573fb69c04e191b07d9054ffa7e1be67a20f8d7e2c7d5536f277032
source_summary_hash: 2fc18b45149c946db7ecbee73c6e3ec396421ade5474b03da375da160ba94777
generated_at: '2026-11-16T15:50:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we combine the two approaches through a novel control variate that
  produces
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 6937a852eaab3a4e4cf40fbaae48f1549b61f9c2be450545a52a84fb09e2e6eb
---

# REBAR: Low-variance, unbiased gradient estimates for discrete latent variable models

REBAR is a gradient estimator for models with discrete latent variables. REINFORCE-style estimators are unbiased but high-variance, while Gumbel-Softmax/Concrete relaxations are low-variance but biased; REBAR builds a control variate from the difference between a REINFORCE estimate on the relaxed model and a reparameterized gradient, with conditional marginalization over z|b exploiting its reparameterizability, yielding an unbiased, low-variance estimate. The report also modifies the Concrete relaxation so its high-temperature limit relates to MuProp (SimpleMuProp), and since the estimate is unbiased for all temperatures λ, λ can be optimized online to further reduce variance without tuning that hyperparameter. In a toy problem, biased Concrete estimates converge to a suboptimal stochastic solution while unbiased estimates reach the optimum; on statically binarized MNIST and Omniglot (sigmoid belief networks) and a structured prediction task predicting bottom half-pixels from top halves on MNIST, REBAR has the lowest gradient variance (log scale) in most configurations and typically converges faster to better variational lower bounds, e.g., a two-layer linear generative model on MNIST reaches -98.8 versus -99.6 for NVIL and -99.62 for Concrete(0.1). Naive multi-layer REBAR requires one forward pass per layer.

## Practical use

Provides an unbiased, low-variance gradient estimator for training variational inference and generative models with Bernoulli or categorical latent variables, useful for implementing REBAR, benchmarking against NVIL/MuProp/Concrete, and learning variance-reduction tricks such as online temperature tuning, conditional marginalization, and common-random-number coupling; source code location included.

## Evidence and limitations

Experiments cover only binary/categorical latent variables on SBNs, MNIST and Omniglot plus one toy problem; naive multi-layer implementations need n forward passes and roughly twice NVIL's compute. Better training lower bounds do not directly imply better test log-likelihood—the authors observed test-set overfitting that switching inference networks did not fully resolve—and RL applications and Q-function extensions are only proposed, not experimentally validated.

[Source](https://arxiv.org/pdf/1703.07370)
