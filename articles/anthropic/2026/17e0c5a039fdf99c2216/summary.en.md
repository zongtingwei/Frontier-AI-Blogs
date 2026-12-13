---
article_id: 17e0c5a039fdf99c2216
source_content_hash: dfe952ff5f9b0b4e290e4266cedc687c8f74912100d87b29e9607aae9e912ae7
source_summary_hash: 49843e11e43a9aad372e09ecb839d772acfc1990dd5a1a16b30a4e0231b7bb69
generated_at: '2026-12-13T12:41:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Opus 4.7—operating without human assistance—was about 20 times
  faster than the fastest human team
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:27+00:00'
  input_hash: 71650042d9c1a39750dc45441f3c01a030742f48b276fad56df46e8e200eeb60
---

# Project Fetch: Phase Two

Anthropic re-ran its August 2025 Project Fetch experiment, having Claude Opus 4.7 independently complete tasks in Claude Code at maximum effort, such as connecting robot dog sensors and detecting a beach ball, without human assistance. On four tasks that human teams had all completed, Opus 4.7 averaged 9 minutes 35 seconds—about 37.7x faster than teams without Claude and about 18.9x faster than the Claude-assisted teams from the earlier run—with roughly 1,045 lines of code. However, the model still could not precisely retrieve the beach ball autonomously, and harder robotics problems such as low-level actuator control were not addressed.

## Practical use

Provides measured speed, code size, and reliability data for Claude at the time on real robot manipulation tasks, plus its failure mode (closed-loop fine control), useful for assessing LLM capability boundaries in physical-world tasks.

## Evidence and limitations

Only three trials with a very small sample, tasks limited to an official subset of robot dog challenges, and no evaluation of low-level control policy development. The findings are observations from a single experiment by one vendor at the time and do not constitute a general proof of robotic capability; the authors also note the core robotics problems remain unsolved.

[Source](https://www.anthropic.com/research/project-fetch-phase-two)
