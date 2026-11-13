---
article_id: 22f524cf064dacee6ccf
source_content_hash: 45890d944ef8d30d126b128ae8dfe6f0f080a63f320b4dcd33ef5da85e56e01b
source_summary_hash: c9b6c38700f6c489a77257413cc797912eca0069136d371a26bb860d2c9d1f0c
generated_at: '2026-11-13T10:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each LOLA agent adjusts its policy in order to shape the learning of
  the other agents
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: d8673206ebf7370fcbeff37922a134ed1eac9d8b4f7b036bc0dd539a14e990dc
---

# Learning to model other minds

The article introduces Learning with Opponent-Learning Awareness (LOLA), where an agent predicting the opponent's next learning step when updating its own policy and deliberately shaping that update to increase its future returns. In iterated prisoner's dilemma and coin games, the paper reports the emergence of reciprocal cooperation; the method can either use the opponent's policy or build opponent models from behavior trajectories. The article also notes that its strong performance depends on large batches and full trajectories, with high compute and memory costs, and that the opponent-modeling variant can be unstable.

## Practical use

It helps readers understand how to explicitly account for opponents' learning updates in multi-agent training and serves as an algorithmic reference for research on selfish cooperation and opponent modeling.

## Evidence and limitations

The cooperation results are limited to the games described and do not amount to human-like theory of mind; opponent-modeling errors, training instability, and resource costs restrict applicability.

[Source](https://openai.com/index/learning-to-model-other-minds)
