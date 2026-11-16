---
article_id: 2fce942bef9f44eb17ef
source_content_hash: 68c5a4671693d60eb0e4dd678b6115f2bf03ae4e44e6b675d7de071a2295587e
source_summary_hash: 574a5ce29c42301d27ab03576e7b997f64f4d1853bdd0db95f043d5199fabc30
generated_at: '2026-11-16T06:35:08+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Always-on agents are stateful and proactive, meaning they manage context
  across sessions and take actions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:38:14+00:00'
  input_hash: 072c3d2c54810aebb6c3adfadc8bdc5a332823dcbcc08dc50301440ecaa145c5
---

# Five core primitives for building always-on agents

The article describes an architecture in which always-on agents spend most of their time asleep, wake for event-triggered runs, execute tasks within sessions, and write state back to storage. It breaks down five core primitives—an event inbox, timers, memory, permissions, and an outbox—and implementation details such as database tables for event queues, a single worker to prevent concurrency conflicts, storing only information that cannot be queried again, proxy-based credential injection, and deferred tool calls for high-risk operations.

## Practical use

It provides an implementable architecture reference for persistent background agents that act proactively, such as scheduled reminders and monitoring products. Practical engineering guidance covers event deduplication, event batching, session compression, and message-frequency tuning.

## Evidence and limitations

This is an official engineering guide based on experience with Claude products, including Claude Code's auto mode and the memory tool. Specific cost figures—including a reported 78% lower cost per solved task for Opus 5.5 versus Opus 5 on one long-horizon coding benchmark—come from official benchmark reports, and actual results vary by workload.

[Source](https://claude.com/resources/articles/building-always-on-agents)
