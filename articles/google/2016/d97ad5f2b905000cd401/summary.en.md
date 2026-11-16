---
article_id: d97ad5f2b905000cd401
source_content_hash: 33a212a1fda2a530c10cf7daa269b8152cfa7031166f01a2a834c4b65dbd8487
source_summary_hash: f9640f772d7b472be0c2f3898ee7898202090c89b585a9823ecf1c7b13eb028a
generated_at: '2026-11-16T15:51:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: SRNN outperforms all the competing methods for speech modeling
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: fd2ef66e862d5a1aa5ab6f7a27a1c5b843e23f73bf74ea4ae63e5970cef3e7cd
---

# SRNN: A Sequence Generative Model Combining Stochastic State-Space Layers with Deterministic RNNs

The paper proposes the stochastic recurrent neural network (SRNN), stacking a deterministic RNN (implemented as a GRU) with a nonlinear state-space model (SSM): the RNN captures long-term dependencies, while the SSM layer models stochastic latent variables z1:T with Markov structure, and the two are coupled via skip connections to generate observations. For inference, the paper exploits the conditional independence structure of the true posterior to design a structured variational inference network, uses a backward-recursing GRU for smoothing (leveraging future information), and introduces the Resq parameterization, which learns the residual of the variational mean relative to the predicted prior mean to prevent the inference network from collapsing into imitation of the prior. On the Blizzard and TIMIT speech datasets, SRNN (smooth+Resq) reported ELBO lower bounds of approximately ≥11991 and ≥60550, substantially exceeding VRNN and RNN baselines; on four polyphonic music MIDI datasets it performed comparably to NASMC, TSBN, and other methods.

## Practical use

Useful for readers studying sequence generative models and structured variational inference: it explains the decoupled RNN/SSM layer design, how to build inference networks from posterior factorization, and the Resq residual parameterization trick that addresses KL-term collapse. The paper includes full experimental settings (GRU units, KL annealing schedule, learning rates) and open-source code (github.com/marcofraccaro/srnn), enabling reproduction or modification of stochastic RNN architectures.

## Evidence and limitations

Results are reported as ELBO lower bounds (not importance-sampling-estimated log-likelihoods), so they are not fully comparable to competing methods that report importance-sampling numbers; evaluation is limited to Blizzard and TIMIT raw audio under specific preprocessing and four MIDI music datasets, with speech results based mainly on a single-speaker (Blizzard) and 630-speaker (TIMIT) setup. The implementation uses Theano/Lasagne with training times from that era's hardware; the authors note smoothing outperforms filtering, that Resq helped in 3 of 4 speech settings, and that differences were small on music datasets, so conclusions hold within the scope of these experiments.

[Source](https://arxiv.org/pdf/1605.07571)
