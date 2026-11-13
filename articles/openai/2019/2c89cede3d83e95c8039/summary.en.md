---
article_id: 2c89cede3d83e95c8039
source_content_hash: f48aa978e79c02faa7c44304896521e11bc92b4a20510dffbf98bde24a894bae
source_summary_hash: 0cd023304aaa12374c8d5eb24039a8121c74cd10f91f8400132a0cad85cf8917
generated_at: '2026-11-13T10:50:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We developed a distributed training system and tools for continual
  training
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: a7c0f6dcf9edb71b30d3c3cd2e67d12e12ed59e8f95c75d7270207a76e6a8f3b
---

# Dota 2 with Large Scale Deep Reinforcement Learning

OpenAI Five defeated Dota 2 world champion Team OG on April 13, 2019, demonstrating superhuman performance from self-play reinforcement learning on a complex game. The system used existing RL techniques, learning with batches of roughly two million frames every two seconds, supported by a distributed training system and continual-training tools over ten months. The paper identifies long time horizons, partial observability, and complex state-action spaces as the task's main challenges.

## Practical use

A case study of large-scale self-play, distributed training, and long-term continual training, showing what existing algorithms achieve when training is scaled up.

## Evidence and limitations

Only an abstract is provided, without match rule restrictions, full evaluation protocols, or compute costs; a win in a single game does not demonstrate cross-task general capability.

[Source](https://openai.com/index/dota-2-with-large-scale-deep-reinforcement-learning)
