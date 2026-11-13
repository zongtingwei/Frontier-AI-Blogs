---
article_id: c293a6f13793e2c8e82e
source_content_hash: 2fc5fe1e9c98be481e7e5dda957cafa06162f902eb6823b755d9389519754499
source_summary_hash: bda31397611d6dc26cf5c539c6165d71c493b94834096cdb144f565c5cb3c92c
generated_at: '2026-11-13T15:53:27+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: LOLA agent directly shapes the policy updates of all opponents
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 87f75f063fd7d9a94d7a73d27efdd5de252b26728144828f614a4483b0c3f7c5
---

# LOLA: Encouraging Multi-Agent Cooperation Through Opponent-Learning Awareness

LOLA optimizes an agent's return by anticipating one opponent-learning step and differentiating through the opponent's parameter update, using a second-order correction to actively shape its learning; the method is derived with exact value functions, extended to deep reinforcement learning through likelihood-ratio policy-gradient estimates, and adapted to replace direct opponent-parameter access with behavioral-cloning-style opponent modeling. Evaluated on the iterated prisoner's dilemma, iterated matching pennies, and Coin Game, exact-gradient experiments over 50 training runs yield a mean normalized discounted prisoner's-dilemma return of −1.06 for LOLA versus −1.98 for independent learning, more stable convergence toward the matching-pennies Nash strategy of each player choosing heads or tails with 50% probability, and the highest mean return among the compared algorithms in a prisoner's-dilemma round-robin tournament. With deep recurrent policies in Coin Game, approximately 80% of the coins LOLA collects match its own color, falling to approximately 60% with opponent modeling, indicating that cooperation can persist with reduced performance; the tested higher-order updates provide no further benefit, but the report does not prove resistance to exploitation by general learning rules or global-search attacks.

## Practical use

The work provides a method for comparative studies of multi-agent nonstationarity and reciprocity, distinguishing prediction of opponent actions, prediction of opponent updates, and active influence over opponent learning. Exact-gradient, sampled-gradient, and opponent-modeling settings help analyze cooperation benefits and information requirements.

## Evidence and limitations

Evidence comes from three two-agent simulation tasks and does not directly extend to real interactions or groups of arbitrary size; the basic update requires opponent parameters and assumes a single learning step, while the derivation also omits a gradient-dependence term. Opponent modeling increases gradient bias and variance, and the lack of gains from higher-order methods is specific to the experiments rather than a general guarantee of stability or resistance to exploitation.

[Source](https://arxiv.org/pdf/1709.04326)
