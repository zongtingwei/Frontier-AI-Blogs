---
article_id: 2fce942bef9f44eb17ef
source_content_hash: 7c65d4ef8f9b2fb590da0366a92742254777c0ae987f0e21316985c1386cb5eb
source_summary_hash: 51560d882f4d3078783f774b8da92ae93b502932f4296694d368c58708e3cee7
generated_at: '2026-12-20T01:21:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: always-on agents are stateful and proactive, meaning they manage context
  across sessions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-20T01:21:48+00:00'
  input_hash: 3032938ac8202412b731a8f0522acea1e707db7f68cdd085c297e175cbefb225
---

# Building always-on agents

An official resource article explains the runtime model for always-on agents: the agent works in a recurring cycle of "event arrives, run in session, write back state, sleep," rather than being truly always online. It details five core primitives and how to implement them: an event inbox (persistent event table plus worker), timers (follow-up and schedule types, triggered by scheduler polling), memory (storing only content that cannot be re-queried, such as user instructions, preferences, and progress), permissions (credential proxy, auto-mode classifier, deferrable tool calls), and an outbox (results delivered by a dispatcher). It also notes that per-run context loading should stay lean, with prompt caching used to reduce costs.

## Practical use

Useful for designing background agent architectures that maintain state across sessions and act proactively; the five primitives' data tables and component breakdown (inbox, timer tables, memory file directory, credential proxy, outbox) can be adopted directly, along with engineering practices like event deduplication, a single worker, batch-merging events, and tuning message frequency via evals.

## Evidence and limitations

This is architectural guidance, not directly deployable code. The article is implemented against the authors' own products such as Claude Code and the Messages API, and cost figures (e.g., Opus 5.5 solving tasks at 78% lower cost per task than Opus 5 on a long-horizon coding benchmark, and 40% lower on typical workloads) come from a single self-reported benchmark.

[Source](https://claude.com/resources/articles/building-always-on-agents)
