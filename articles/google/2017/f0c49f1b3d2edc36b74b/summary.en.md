---
article_id: f0c49f1b3d2edc36b74b
source_content_hash: 48c43700b032dbe9bbe3406ddaef4d8ba96a57e6c5265b480100ac587dc60692
source_summary_hash: cf14ef5ca6ef9beb28def3eca06e7ec60b3212931a1711d01ea01bb88e284f60
generated_at: '2026-11-16T15:50:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the learned DNC optimizers are close in performance to the engineered
  optimizers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 809cc9fe7009b6670d7673675f061f649469ee1542f9449cf10639c325fb3581
---

# Learning to Learn without Gradient Descent by Gradient Descent

The report proposes training RNNs (LSTM and DNC) via meta-learning as gradient-free black-box optimizers: it samples many differentiable synthetic functions from GP priors as the training distribution, trains with BPTT and Adam, grows trajectory length via curriculum learning from T=10 to T=100, and compares three meta-losses (sum loss, observed improvement, and expected improvement). On the training distribution and benchmarks like Branin and Hartmann, the DNC optimizer converges faster than Spearmint, TPE, and SMAC at dimension 6 and above within the T=100 training horizon; running 100 steps (excluding objective evaluations) takes about 0.1s for DNC and 0.02s for LSTM versus thousands of seconds for Spearmint. Transfer experiments cover GP bandits, a particle control problem (6 parameters), HPOLib hyperparameter tuning, and ResNet training on CIFAR-100 with 6 hyperparameters, with a 5-parallel-proposal variant performing comparably or slightly better than the serial version.

## Practical use

Shows how to distill acquisition-function policies into an RNN via meta-learning, replacing Bayesian optimization's per-step acquisition optimization. The report contrasts the three meta-losses (EI and OI beat sum loss), describes the input encoding for parallel evaluation, and gives runtime data within a 100-step horizon, useful for method selection in gradient-free optimization and future meta-learned optimizer research.

## Evidence and limitations

The advantage holds only within the training horizon (T=100), and training longer horizons is difficult. A separate model must be trained per input dimension (the architecture does not support variable dimensions), training requires differentiable objectives for backpropagation (test time does not, otherwise REINFORCE approximations are needed), and comparisons rest on the authors' reported experimental setup (random shifts, scaling, flips, dimension permutations, and specific benchmarks) rather than independent replication; the EI loss is costly due to GP computation, and a GP-UCB loss performed poorly in preliminary experiments and was not adopted.

[Source](https://arxiv.org/pdf/1611.03824)
