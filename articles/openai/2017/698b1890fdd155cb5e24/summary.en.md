---
article_id: 698b1890fdd155cb5e24
source_content_hash: d8f5d83fecf1be352c0328e291aae96c5532aaa56f01fb1a293c6e41752917ca
source_summary_hash: a6a820df952601c4db92c38140428b89c250a3fcf20913fcb27fb76f55650089
generated_at: '2026-11-13T10:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The underlying technique was developed as a step towards safe AI systems
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:07+00:00'
  input_hash: 07cbd64ac430da76a2bf1deb0a17285055bbe0ae39cd0e9d94a7751575925a96
---

# Gathering human feedback

The article introduces the then-open-sourced RL-Teacher, which trains agents using occasional human feedback, targeting reinforcement learning problems where rewards are hard to specify by hand. The system includes a reward predictor trained on human preferences, a sample agent that learns from the predicted reward, and a web app for collecting feedback, with three algorithms including PPO pre-integrated. The article states the system is under a thousand lines of Python code excluding the agent, and provides project documentation.

## Practical use

It helps readers understand how human feedback connects reward modeling with policy training, and offers a module breakdown for building small feedback-collection experiments.

## Evidence and limitations

This is a tool release announcement, with no data on feedback sample requirements, performance comparisons, or safety validation; being motivated by safe AI does not mean the system has been proven safe.

[Source](https://openai.com/index/gathering-human-feedback)
