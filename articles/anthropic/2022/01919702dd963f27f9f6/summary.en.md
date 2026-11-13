---
article_id: 01919702dd963f27f9f6
source_content_hash: 3075ad6a5efec54063e2d2ad42b5fcae2f7ba8086185544a63cbc6bdc0fed17f
source_summary_hash: 33e3e200fb838fa2329a3b7282f9871be593d8269ca29bd34addb0844c90f865
generated_at: '2026-11-13T10:50:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We apply preference modeling and reinforcement learning from human
  feedback
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:23+00:00'
  input_hash: 85a78128a65517da96e6006a019464f63f6be4c236989ab821f3ab6296d732f3
---

# Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback

The research uses preference modeling and reinforcement learning from human feedback (RLHF) to fine-tune language models into helpful and harmless assistants, reporting that this alignment training improved performance on almost all NLP benchmarks tested and remained compatible with specialized training like Python coding and summarization. The study also explored online training that updates the preference model and policy weekly with new human feedback, and found the RL reward is approximately linearly related to the square root of the policy's KL divergence from the initial model.

## Practical use

Provides a research reference for comparing the compatibility of alignment training with specialized capability training and for designing iterative pipelines that continuously collect human feedback.

## Evidence and limitations

The input is a summary only, without specific benchmarks, model sizes, or effect numbers; the reported improvements and the approximate relationship cannot be directly extrapolated to all tasks or training setups.

[Source](https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback)
