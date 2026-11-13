---
article_id: 9a17e7add848af00dc53
source_content_hash: 365800eec2ca64ee62b76d2ccc9cf0cf9ed5e009fb84ce9631e2af6a1812956c
source_summary_hash: f7d1e318d77fe24af9b286c9ae10ccbbc4c5e57a8e4b7c148288982c85100943
generated_at: '2026-11-13T10:48:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The most important technique was durable project memory. I wrote the
  spec, plan, constraints, and status
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: 704e8390c9964faa5e8cee5993896be264fb2410140619963508e9c275ad1dc1
---

# Run long horizon tasks with Codex

The article documents an experiment building a design tool from an empty repository: GPT-5.3-Codex ran continuously for about 25 hours at the Extra High reasoning setting, using roughly 13 million tokens and generating about 30,000 lines of code. The author wrote requirements, milestones, execution specs, and status into persistent documents, requiring tests, checks, and failure fixes at each stage. The final result implemented canvas editing, collaboration, history recovery, and export features, but was not yet production-ready.

## Practical use

Offers a reusable organization method for long tasks: fix acceptance goals, split into verifiable milestones, maintain a decision log, and let automated checks continuously feed back to the coding agent.

## Evidence and limitations

The evidence comes from a single author experiment with no control group or cross-project success rates. Runtime, code volume, and passing stage checks do not equal production quality or general reliability.

[Source](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex)
