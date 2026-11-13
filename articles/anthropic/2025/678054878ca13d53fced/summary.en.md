---
article_id: 678054878ca13d53fced
source_content_hash: 288e58c789c3f9be7f32ca37e381f456b9544def9dd243e04ddfc60f5d52b084
source_summary_hash: ccd3509896a0bd2992cd899e93c46e46cbe638a665165deb3817ad3a3d3b0c26
generated_at: '2026-11-13T10:49:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The key insight here was finding a way for agents to quickly understand
  the state of work
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:18+00:00'
  input_hash: a1804b78772cd78933004b10b755f85a0cd269ef01e28e12c9ca279d52f6209b
---

# Effective harnesses for long-running agents

Addressing coding agents losing progress across context windows, taking on too much at once, or prematurely declaring completion, the article proposes a two-phase framework of initialization and follow-up coding. The first session establishes a feature list, startup scripts, a progress file, and an initial Git commit; subsequent sessions advance features one by one and leave structured handoff records. The team emphasizes checking existing features first and verifying end-to-end via a browser to reduce cases where code was modified but not actually working.

## Practical use

Concrete engineering guidance for long-task agents on persistent state, task decomposition, session handoffs, and completion verification, especially for multi-session full-stack web app development.

## Evidence and limitations

These are experimental approaches for web app development and are not proven generalizable; browser tools and visual capabilities still miss problems, and whether multi-agent architectures are superior remains undetermined.

[Source](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
