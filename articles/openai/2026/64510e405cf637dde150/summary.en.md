---
article_id: 64510e405cf637dde150
source_content_hash: 480f3d1becc4e98a2ad9c375b7bc0ccdf8740924f4669a5f6c9433167a645ed5
source_summary_hash: 4df463a6cce7ec682b7b4103ba05bee75b1a5c742a5ce444cf7c0001af4d0754
generated_at: '2026-11-13T10:48:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Server-side compaction keeps long runs moving by managing the context
  window and compressing conversation history automatically.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:11+00:00'
  input_hash: e40bb9f62b41a0b7e5c1b6def951d9204e0a53bca6b54aaf8197ebf7db54d961
---

# Shell + Skills + Compaction: Tips for long-running agents that do real work

The article explains how to combine Skills, the shell, and server-side context compaction to let agents sustain data processing, file updates, and application development. Skills load reusable procedures on demand, the shell provides the execution environment, and compaction maintains continuity over long tasks; practical tips cover explicit skill trigger conditions, negative examples and templates, container reuse, and saving deliverables. Security design emphasizes organization- and request-level network allowlists plus credentials injected via domain_secrets, with a Glean-specific evaluation showing the effect of how skills are organized.

## Practical use

Serves as an engineering checklist for long-task agents, improving procedure reuse, context management, file deliverables, and controlled network access.

## Evidence and limitations

Glean's accuracy and latency improvements come from one specific workflow and cannot be generalized to all agents. Skills and context compaction also do not guarantee correctness or fully deterministic execution.

[Source](https://developers.openai.com/blog/skills-shell-tips)
