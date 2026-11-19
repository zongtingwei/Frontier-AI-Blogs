---
article_id: 2fce942bef9f44eb17ef
source_content_hash: 34510faba3c7ea6933ecc2f006c1030254946fc8dda4255f122ac2c28e0e3eba
source_summary_hash: e5dec455a1ef2581b5874dac2f82a7ee660dd639e2ec504562edbdbd65bf0955
generated_at: '2026-11-19T03:46:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'The surrounding architecture of an always-on agent has five core primitives:
  an event inbox'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:47:00+00:00'
  input_hash: a025dc162b36aa8e99399a4bdccdd6966d7dadc0e3868aed4c1d0ecb64bc4464
---

# Building Always-on Agents

An architecture guide for always-on agents, which mostly sleep and run periodically in response to events. It describes a core loop and five primitives: an event inbox (with deduplication, a single worker, and batching practices), timers (follow-ups and schedules), memory (directory-based storage of four file types: user instructions, notes, message history, and task progress), permissions (agent-injected credentials, an auto-mode classifier, and deferrable tool calls), and an outbox. It recommends concrete implementations, such as a database table for the inbox and storing in memory only information that cannot be looked up again.

## Practical use

Offers teams converting existing agents into proactive, cross-session, continuously running systems a concrete architectural blueprint with implementation details, including minimal implementations (database tables plus a background service) and how to avoid common failure modes.

## Evidence and limitations

It is an official engineering guide illustrated with the Claude ecosystem (Claude Code, Messages API, etc.) as of writing. Its cost data comes from specific benchmark reports (e.g., Opus 5.5 reducing per-task cost by 78% vs. Opus 5 on a long-horizon coding benchmark) and does not generalize; the architecture advice should be validated against your own systems.

[Source](https://claude.com/resources/articles/building-always-on-agents)
