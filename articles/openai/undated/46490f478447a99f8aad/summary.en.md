---
article_id: 46490f478447a99f8aad
source_content_hash: c847b1e998bb7440bb7859d50f2333a9d36fe043f76d5cc2e08961f3820f2142
source_summary_hash: 816af77b7cf84289fc2e323960df097439bd7ccdc79db8a4cda2423bcb7041fa
generated_at: '2026-11-13T15:53:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We present a method using reinforcement learning to solve the task
  of block stacking shown above.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 544b70c58e809f2be7a99ec3226bef1379e6482a01fddde6e8a1d768475cf3cb
---

# Using Demonstrations to Ease Sparse-Reward Exploration in Reinforcement Learning

The report extends DDPG and Hindsight Experience Replay (HER) with a separate demonstration replay buffer, an auxiliary behavioral-cloning loss, and a Q-filter that applies imitation only when the value network rates the demonstrated action above the current policy's action, optionally resetting training episodes to intermediate demonstration states to expose the policy to high-reward states; experiments use a simulated Fetch arm in MuJoCo, object-position observations, and 100 human demonstrations for continuous-control and multistep stacking tasks. Relative to HER, pushing and sliding required approximately one-quarter and one-half as many steps to converge, respectively, and the method solved pick-and-place where HER failed under the tested conditions; with fully sparse rewards, three-block stacking reached 99% success without resets and four-block stacking reached 54% with resets, while six-block stacking reached 32% with per-block rewards and resets. Ablations found behavioral-cloning loss especially important for long tasks, while Q-filter improved shorter tasks inconsistently on longer ones and resets could hurt simpler tasks; stacking figures are medians of each seed's best success rate, the six-block task used only one seed, and all results are simulated rather than evidence of reliable physical-robot performance.

## Practical use

The method provides a comparable approach to incorporating demonstrations into sparse-reward continuous control. Its ablations clarify the roles of ongoing imitation constraints, value-based filtering, and resets to demonstration states, helping guide robotic simulation experiments and baseline selection.

## Evidence and limitations

Difficult tasks require extensive interaction, demonstrations were manually screened—with more than half rejected during collection for six-block stacking—and arbitrary-state resets depend on environment support. Four- and five-block tasks each used only two random seeds and the six-block task only one, while reporting best-performance statistics does not establish training stability or real-world deployment success rates.

[Source](https://arxiv.org/pdf/1709.10089)
