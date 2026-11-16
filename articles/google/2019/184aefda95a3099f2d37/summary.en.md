---
article_id: 184aefda95a3099f2d37
source_content_hash: afb7da8d8d85c653a7bf6cf8b9f1e9858714ef634f855b05b056bcfde70a605b
source_summary_hash: 937cbaf8b46f94b5da8f3a5ff8c7635654b4a1d7b4bd653a30a980ab9a03eb54
generated_at: '2026-11-16T11:05:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: AlphaStar was ranked above 99.8% of active players on Battle.net, and
  achieved a Grandmaster level
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:13+00:00'
  input_hash: 0780ce550245f841e6654ba716e8468239e5046a2822f4ab83d1e4960f4d6cfe
---

# AlphaStar Reaches Grandmaster Level in StarCraft II via Multi-Agent Reinforcement Learning

The blog reports follow-up AlphaStar research: under professionally approved constraints (a camera interface and a cap of 22 agent actions per 5 seconds), the agent played anonymously on the official Battle.net ladder and achieved Grandmaster level for all three races (Protoss, Terran, and Zerg), ranking above 99.8% of active players. Core techniques include League training (main agents alongside exploiter agents that expose their weaknesses), imitation learning to initialise policies with distillation to prevent forgetting, and a new off-policy reinforcement learning algorithm.

## Practical use

Understand concrete methods for open-ended learning in vast action spaces (up to 10^26 possible actions per time step): how the League mechanism addresses forgetting and strategy cycles in self-play, and how imitation learning and latent variables guide exploration; methodologically valuable for multi-agent reinforcement learning researchers.

## Evidence and limitations

Results are limited to the StarCraft II game environment and were obtained under artificially imposed action-rate and view restrictions; the blog also quotes professional players noting the system still has identifiable weaknesses. The blog expresses only hope—not demonstrated validation—that these methods may transfer to real-world domains.

[Source](https://deepmind.google/blog/alphastar-grandmaster-level-in-starcraft-ii-using-multi-agent-reinforcement-learning)
