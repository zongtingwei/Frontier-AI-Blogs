---
article_id: 56803ee8b1e9eae8b6c4
source_content_hash: 071bc86ec9e9e9238cbc9c9df44711d2771eabcce396eb24d5d99fd7bf1f9084
source_summary_hash: 1ebfb1af89abca73e1e9f140d388f2aee5e409a48e0c0d500650410fe71a0144
generated_at: '2026-11-13T15:53:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we can compute a separate baseline for each factor, whose value can
  depend on all
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 7af71a559992c1cde9696d4b8a8f4a26a827295a9489e077527e101c09b7557f
---

# Reducing Policy-Gradient Variance with Action-Dependent Factorized Baselines

To address high policy-gradient variance, the report exploits policy factorization to construct a baseline for each action component that depends on the state and other action components but not that component's sampled value, proves that subtraction remains unbiased under conditional independence, and derives optimal baselines and variance differences relative to state-only baselines under an additional gradient-component orthogonality assumption. The implementation fits a single action-value function and generates baselines through Monte Carlo marginalization or by replacing the sampled coordinate with its mean action; continuous-control experiments use random Fourier feature baselines with matched trainable parameter counts and natural policy gradients, reporting better learning on Hopper, HalfCheetah, Ant, and a 30-dimensional dexterous-hand door-opening task, with similar performance from the two marginalization approximations. Across five random seeds in synthetic target-matching experiments, mean iterations to a specified threshold fall from 671.5 to 595.5 in the 2,000-dimensional task, an 11.3% reduction, but do not improve in the 12-dimensional task; blind peg-in-hole and two-agent communication experiments also show faster learning when baselines receive extra training-time information, although all results are simulated or synthetic and practical configurations using GAE still involve a bias–variance tradeoff.

## Practical use

The work offers a reusable variance-reduction approach for high-dimensional continuous control and multi-agent training, including how to give only the training baseline extra state information while preserving the deployed policy's observation constraints. Comparisons with controlled parameter counts also provide a useful evaluation design.

## Evidence and limitations

The optimality analysis requires the additional gradient-orthogonality assumption, whereas the unbiased baseline construction itself does not; generally correlated actions require baselines tailored to their dependency structure. The roughly 10% improvement concerns iterations to a threshold in a specific synthetic task, not runtime or universal benefits, and practical performance is also affected by value-function approximation errors and bias introduced by GAE.

[Source](https://arxiv.org/pdf/1803.07246)
