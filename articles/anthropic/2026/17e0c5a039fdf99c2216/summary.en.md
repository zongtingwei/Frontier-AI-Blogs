---
article_id: 17e0c5a039fdf99c2216
source_content_hash: 5a0e90d3e210ecc76c87dd790573315e47376d16463b77d4853e126a51d406c5
source_summary_hash: 66ea8ea899d883c89d1c525e15d3a013c2a56dfdacc56f81839f04f1296500e8
generated_at: '2026-11-13T10:45:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we ran three trials of Opus 4.7 using adaptive thinking with effort
  set to maximum
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: 840f2c6e47b904ee566b8412aa72d4354453154ec01400fcc85016bb60dc5a12
---

# Project Fetch: Phase two

The research ran three trials evaluating Claude Opus 4.7 in Claude Code connecting to a robot dog's sensors, writing control programs, and detecting a beach ball, compared against a prior team of non-robotics experts. On the four tasks both teams completed, the model's total time was about 9 minutes 35 seconds, roughly 19x faster than the human team using Claude. However, the model still failed to autonomously push the ball back to the starting point, and the trials did not involve developing underlying locomotion control policies.

## Practical use

Helps distinguish language model progress on robot interface integration and program writing from physical closed-loop control ability, informing the design of narrowly scoped robot-assisted programming experiments.

## Evidence and limitations

There were only three model trials, compared against a prior non-expert team. Researchers still handled device connection, prompts, and approving commands and task progression, so the speed advantage cannot generalize to broad robotics capability.

[Source](https://www.anthropic.com/research/project-fetch-phase-two)
