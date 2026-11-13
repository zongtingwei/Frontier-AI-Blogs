---
article_id: 56d6045081cdd455349b
source_content_hash: 5aef0c736daca0d5a0f8e7f00ed89142e2402e0092776558d6ca8dbac799ba0a
source_summary_hash: fb75e015ca927addd0753af87d3e66eb40f3cc0e3ade728782552679bf7496cb
generated_at: '2026-11-13T10:51:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Every agent that you create is locked down from a permission standpoint
  by default
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:02+00:00'
  input_hash: be30d75b0f5395ffe0c411b3d50566d00657b8a86853f7cf5241055726d34ad8
---

# How Notion ships and scales agents with Claude Managed Agents

Notion launched External Agents on Claude Managed Agents; three weeks after launch customers had created about 18,000 agents, with 90% of activity triggered automatically. The managed layer handles long-running tasks, memory management, and code sandboxes, while Notion provides task boards, shared context, and approval-based collaboration. The team splits agents into survey, plan, and build roles, defaults them to private with tiered permissions, and captures work norms as skills.

## Practical use

A concrete division-of-labor reference for enterprise agent platforms: infrastructure managed, business platform responsible for knowledge, triggers, permissions, and human review.

## Evidence and limitations

Usage and prototype-development speedups come from early launch data and personal experience without controlled evaluations; the claim of 90% cost reduction from caching at the top of the article is intro material from a different case.

[Source](https://claude.com/customers/notion-qa)
