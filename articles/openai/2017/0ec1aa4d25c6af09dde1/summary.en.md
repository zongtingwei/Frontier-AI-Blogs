---
article_id: 0ec1aa4d25c6af09dde1
source_content_hash: d58d65f9a92e54da936db6eefe6c4a5bb62c2f72b4a7c3aea6a77d4ac0218bac
source_summary_hash: 43e55bcf662e72ed795fcdc6ac3f8fb67af79c5ecbbfc6c2ed879b75a06f9831
generated_at: '2026-11-13T10:56:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We also point out a connection between Q-learning methods and natural
  policy gradient methods.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 6bad008cecc42d0b9c54fb391cffe39eb305169509249b01fe51f83e52101000
---

# Equivalence between policy gradients and soft Q-learning

The summary reports that under entropy-regularized reinforcement learning, soft Q-learning is exactly equivalent to a policy gradient method, and the authors point out a connection between Q-learning methods and natural policy gradient methods. They report that the entropy-regularized version performs comparably or slightly better on Atari than the standard version, and they construct a Q-learning method that needs no target network or ε-greedy exploration schedule and whose learning dynamics resemble A3C.

## Practical use

Provides a theoretical lens for unifying value-based learning and policy optimization, useful as a reference for comparing algorithm update mechanisms and exploration regularization.

## Evidence and limitations

The equivalence holds under conditions such as entropy regularization and cannot be generalized to claim all Q-learning and policy gradient implementations are identical. The page offers no proofs, concrete scores, or experimental details.

[Source](https://openai.com/index/equivalence-between-policy-gradients-and-soft-q-learning)
