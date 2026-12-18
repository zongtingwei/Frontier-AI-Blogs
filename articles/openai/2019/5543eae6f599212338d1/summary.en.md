---
article_id: 5543eae6f599212338d1
source_content_hash: 61d0d6fec8a680dd3574e576d464a481ee7cd0bf9ebceefb62ae701c50cdd2bf
source_summary_hash: daa1cfd90a7d92acb96a4831fbd3bfc75d7c8f2126c1bd9b15e8d95cef08f6c3
generated_at: '2026-12-18T02:48:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our experiments consider up to 100M lifetimes of 128 concurrent agents
  in each of 100 concurrent servers.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:50+00:00'
  input_hash: 5e15a4da98f4f71878e922c88538cd00909391832bca7df28e5ff5026723a9a5
---

# Neural MMO: A massively multiagent game environment for reinforcement learning

OpenAI released Neural MMO, a persistent, open-ended multiagent game environment for RL agents that supports large, variable numbers of agents, with experiments using 128 agents in each of 100 concurrent servers. The environment includes procedurally generated maps, food and water foraging systems, and three combat modes. According to the authors, increasing concurrent players expanded exploration, and increasing population size promoted niche differentiation.

## Practical use

Useful for learning the design standards for multiagent RL benchmark environments (persistence, scale, efficiency, scalability) and the PyTorch- and Ray-based distributed training implementation in the released source code.

## Evidence and limitations

The evaluation results are the authors' initial experiments and tournament-style comparisons in their own environment, not third-party verified. The environment was planned for open-source extension at the time, and the original post does not describe subsequent maintenance.

[Source](https://openai.com/index/neural-mmo)
