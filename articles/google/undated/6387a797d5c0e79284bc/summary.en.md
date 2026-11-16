---
article_id: 6387a797d5c0e79284bc
source_content_hash: b2cea20a065f8e9ae4eab61fe44bbc7ec0c316d60b3bf85337c9366ed3508270
source_summary_hash: ebfa257eed45a478a96ec217b87bb3f460003da9e837de6a947591cd3b0a67c0
generated_at: '2026-11-16T15:51:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "agents are systems that would adapt their policy\n               \
  \                          if their actions influenced the world in a different\
  \ way"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:41+00:00'
  input_hash: a8dd67ef2d1608246e80e72b85a1999952013045514a7e535a751b2297cb03fb
---

# Discovering Agents: A Formal Causal Definition of Agents and Discovery Algorithms

This report (arXiv:2208.08345, by Kenton, Kumar, Farquhar, Richens, MacDermott, and Everitt of DeepMind, Oxford, and Imperial College) proposes the first formal causal definition of an agent: a system whose policy would adapt if its actions influenced the world in a different way. It introduces mechanised structural causal models (SCMs) that split variables into an object level and a mechanism level, using structural mechanism interventions to determine whether mechanism edges are terminating edges, thereby identifying decision and utility nodes. Three algorithms with correctness theorems are given: Algorithm 1 discovers an edge-labelled mechanised causal graph from interventional distributions, Algorithm 2 converts it into a game graph to identify agents, and Algorithm 3 performs the reverse conversion. The method is demonstrated on examples including a gridworld mouse, a recommendation system optimizing a human model, Actor-Critic, a modified-action MDP, and a zero-agent case; for instance, one recommendation-system model implies a goal-directed influence path on human belief updating, questioning the reliability of incentive analysis based on graphs alone. The report also discusses the relativity of variable choices (depending on which variables the model includes), modeling guidance, and constraints on the scope of the independent causal mechanisms (ICM) principle.

## Practical use

It helps readers understand how to formally judge, from interventional experimental data, whether a system is an agent and identify its decision and utility nodes. It provides a validation tool for causal graph modeling in AI safety analysis, helping avoid incentive misjudgments from incorrect modeling, and shows that the ICM principle does not apply to data-generating processes involving agent decision rules.

## Evidence and limitations

Algorithm correctness relies on strong assumptions, such as each weakly connected component being an independent agent subgraph, agents achieving subgame-perfect equilibria under all mechanism interventions, and mechanism interventions being able to implement arbitrary functions; cases with shared utility or non-descendant utility in multi-agent settings fail identification. The method assumes access to experimental interventional rather than purely observational data, and the examples are theoretical demonstrations not validated on large-scale real systems.

[Source](https://arxiv.org/pdf/2208.08345)
