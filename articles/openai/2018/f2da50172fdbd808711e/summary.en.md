---
article_id: f2da50172fdbd808711e
source_content_hash: f50c120c1ffd6dd977289e7a1cf902edc4cd6b27eb3a52133ff28ab2388b4216
source_summary_hash: c5a807b303f9be5b17b6b77141422a88c88a5376338297b1d0eda8ed3da65097
generated_at: '2026-11-13T10:50:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Early on in training, the agent begins every episode near the end of
  the demonstration.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: ef5912fb29b04d507d17055eb4a7d70db77b305d4ada384a4fd9a921b6365bb2
---

# Learning Montezuma's Revenge from a Single Demonstration

The article describes using a single human demonstration to build a reverse curriculum: the game starts from states near the end of the demonstration, with the start point moved earlier as capability improves, and PPO directly optimizes score. Officially reported top score is 74,500, showing that strong policies can be learned in this task once hard exploration is bypassed. However, average score dropped to 10,000 under sticky-actions testing and 8,400 under random action perturbations, revealing a clear gap between peak performance and robust generalization.

## Practical use

Offers an experimental approach for sparse-reward tasks that separates exploration from policy learning, and shows how to design curricula from demonstration states without requiring the agent to imitate demonstration actions step by step.

## Evidence and limitations

Training requires access to the full game states in the demonstration and the ability to reset the environment to those states. Results are sensitive to hyperparameters and random runs, with some runs failing to converge, and the full curriculum was not completed on other tested games.

[Source](https://openai.com/index/learning-montezumas-revenge-from-a-single-demonstration)
