---
article_id: ee30ed958850e917adca
source_content_hash: d3160f053c84ee0814d219bf0216d4007d72ebe3360963b540e6d3c81dca684e
source_summary_hash: 3d9f5b5e1f90bd58b6506503f4327b662df22175c65ead9e93b456efe62d91c8
generated_at: '2026-11-13T10:56:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The activations of the RNN store the state of the "fast" RL algorithm
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 32f0e987dbe666376932385cb3f4f4ba7d852653c962ae2c7f9670fffbc12c41
---

# RL²: Fast Reinforcement Learning via Slow Reinforcement Learning

The paper proposes RL², which uses a recurrent neural network to represent a fast RL algorithm whose weights are learned slowly via standard RL. The network receives observations, actions, rewards, and termination flags, and preserves its state across episodes of the same task. According to the official report, in experiments on random multi-armed bandits and finite MDPs, the trained model approaches hand-designed algorithms with optimality guarantees on new tasks, and it demonstrates the ability to handle high-dimensional problems in visual navigation.

## Practical use

It offers a design in which the network's state carries within-task learning while its weights carry cross-task experience, useful for studying task adaptation with few interactions.

## Evidence and limitations

Approaching algorithms with optimality guarantees does not mean RL² itself has the same guarantees; the abstract gives no specific metrics and does not show generalization to arbitrary new tasks.

[Source](https://openai.com/index/rl2)
