---
article_id: 31ad9adfb05ac4219401
source_content_hash: 72b784f619d5990340542c5553596afaa59cb73f20e01c2ca653709698d998db
source_summary_hash: 6b1c030ba0d3ba20c8247a5ef9bc776d3840b2252359473810e0a9b98a8effbd
generated_at: '2026-11-13T10:50:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: With Gym Retro, we can study the ability to generalize between games
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: 68e063aca3583f2cfb34f81d0df75b8454b7a3f98d93c042f8f93b989b466c39
---

# Gym Retro

The article introduces the then-released full version of Gym Retro, extending public game coverage to over a thousand games across multiple emulators for studying cross-game generalization in reinforcement learning. Included integration tools support creating save states, locating memory, designing tasks, and recording and replaying keypress sequences. The article also presents a case of an agent looping for score, noting that algorithms of the time were strong on dense-reward tasks but struggled with sparse rewards and longer-horizon planning.

## Practical use

A platform-design reference for building multi-task RL evaluations, analyzing reward gaming, and saving agent trajectories and human demonstrations.

## Evidence and limitations

Some game integrations were still in beta at the time, and new games require users to supply their own ROMs. Platform expansion itself does not mean cross-game generalization has been achieved, and game scores may diverge from actual task completion.

[Source](https://openai.com/index/gym-retro)
