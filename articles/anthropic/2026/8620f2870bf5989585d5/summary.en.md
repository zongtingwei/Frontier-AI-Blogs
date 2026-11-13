---
article_id: 8620f2870bf5989585d5
source_content_hash: c59b055c19f815c3ab79d027fe2c922a80af0a15e8a0b5a4a9365c919f346a1d
source_summary_hash: 5cbae20544fd6ed3bac88272c7cb8a180992aaf161ee343f29e4c70e62974798
generated_at: '2026-11-13T10:48:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A separate grader evaluates the output against your criteria in its
  own context window
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:09+00:00'
  input_hash: e89b45085de8ac3c17a0dccf12c97efde678864fe45b134eb5b25fcd30cbf61c
---

# New in Claude Managed Agents: dreaming, outcomes, and multiagent orchestration

The article introduces Managed Agents' dreaming, which periodically reviews sessions and memory to distill commonalities and organize memory, with automatic updates or optional user review. Outcomes let independent graders score work against rubrics and drive rework, while multiagent orchestration has a lead agent decompose tasks, dispatch specialists, and share a filesystem, with webhook notifications on completion. Official internal testing reports outcomes improved success rates on some tasks; dreaming was a research preview at the time, with outcomes, multiagent orchestration, and memory in public beta.

## Practical use

An architecture reference for teams needing cross-session experience accumulation, acceptance against explicit criteria, and parallel handling of complex work—covering memory maintenance, quality feedback, and task division.

## Evidence and limitations

The effectiveness figures come from official internal benchmarks or customer tests with limited detail and cannot be directly extrapolated to other tasks; dreaming's improvement mechanism is organizing session memory, and the article does not claim it updates model weights.

[Source](https://claude.com/resources/articles/new-in-claude-managed-agents)
