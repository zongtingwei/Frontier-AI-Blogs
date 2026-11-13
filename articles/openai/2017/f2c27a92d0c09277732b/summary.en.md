---
article_id: f2c27a92d0c09277732b
source_content_hash: bfc9bcc92d7bdb828c53871a96b58b273bf289320b241f6c6eb6c888b75468ce
source_summary_hash: 5017f57f5603815dce06b1237fd9d4b942b79cf9d100f8777eb7fc587f156549
generated_at: '2026-11-13T10:56:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the agent receives only these third-person demonstrations, and is not
  provided a correspondence between teacher states and student states.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:17+00:00'
  input_hash: dcccaa17d80b87b192b2b5f3d49a01562c9218bebd5b23f9ecc57f65a087aade
---

# Third-person imitation learning

This research proposes unsupervised third-person imitation learning, in which an agent learns from demonstrations of a teacher completing tasks from a different viewpoint, without any provided correspondence between teacher and student states. The method uses domain confusion to learn domain-agnostic features, reducing the amount of first-person demonstration data required. The authors report success in three simple environments: a point mass, a reaching task with a robot arm, and an inverted pendulum.

## Practical use

Serves as a research reference for training agents from observed demonstrations of others, focusing on handling viewpoint differences and the absence of cross-domain state pairing.

## Evidence and limitations

The 'unsupervised' setting still takes teacher demonstrations as input. Validation is limited to simple goals and simple environments; the summary gives no performance numbers and does not demonstrate applicability to complex real-world video.

[Source](https://openai.com/index/third-person-imitation-learning)
