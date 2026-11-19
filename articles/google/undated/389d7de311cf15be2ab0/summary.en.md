---
article_id: 389d7de311cf15be2ab0
source_content_hash: 02eeac0932a197403611cd93f3752214c00f4ad6ce5723dd1a01e524342246d6
source_summary_hash: d39ab54104ada6ec8b5b0de96778d046e22ef72ab0cf0181faaedbc57af19d88
generated_at: '2026-11-19T05:33:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Joel Z. Leibo1                          Vinicius Zambaldi1                     Marc
  Lanctot
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:17+00:00'
  input_hash: 292267ae61d7c3b88727a8905de26984afdddfc275cee6bb614b140315b3df69
---

# DeepMind Report: Multi-agent Reinforcement Learning in Sequential Social Dilemmas

The report proposes the Sequential Social Dilemmas (SSD) framework, extending social dilemmas from atomic cooperate/defect choices in matrix games to temporally extended Markov games, retaining the social dilemma inequalities (R>P, R>S, 2R>T+S, plus greed T>R or fear P>S) as the formal definition. The authors run empirical game-theoretic analyses with independent deep Q-network (DQN) agents in two 2D grid games: Gathering (picking apples, where agents can tag opponents with a beam) and Wolfpack (two wolves cooperatively hunting prey, where the team reward rteam exceeds the lone-capture reward rlone). Classifying via empirical payoff matrices shows both games have Prisoner's Dilemma structure under the MGSD paradigm, but as SSDs their behavioral predictions differ: in Gathering, defection (beam attacks) is harder to learn, and aggression (beam-use rate) rises when resources are scarce (large Napple) or conflict costs are low (small Ntagged); in Wolfpack, cooperation (coordinated hunting) is harder to learn, and average wolves per capture increases as capture radius and team reward grow. Experiments also manipulate discount factor (0.99 vs 0.995), replay batch size (1e4/1e5/1e6), and network size (16 vs 64 hidden units), finding that network capacity affects defection tendency in opposite directions across the two games, showing cooperation and defection differ in realized learning difficulty.

## Practical use

It offers a concrete method for formalizing social dilemmas in sequential decision-making (partitioning ΠC/ΠD via behavioral metric thresholds and estimating R/P/S/T with empirical game-theoretic analysis), usable for designing simulation studies of emergent cooperation in multi-agent learning. It also provides a reusable experimental paradigm for intervening on social equilibria through environment parameters (resource abundance, conflict cost, group reward) and agent parameters (discounting, replay batch size, network capacity).

## Evidence and limitations

Conclusions are limited to two 2D grid simulation games with independent DQN learners, a descriptive learning-dynamics study without human behavioral data or real-world intervention validation. Agents lack internal structure corresponding to social-psychology variables, the report itself says it only covers 'habitual' cooperation, and observations are low-dimensional RGB with local view, so extrapolation to more complex environments is unverified.

[Source](https://storage.googleapis.com/deepmind-media/papers/multi-agent-rl-in-ssd.pdf)
