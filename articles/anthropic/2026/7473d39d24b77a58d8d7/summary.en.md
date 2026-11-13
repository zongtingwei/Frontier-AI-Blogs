---
article_id: 7473d39d24b77a58d8d7
source_content_hash: 731eb5531fc490de069c942b4eff81d96cc7fc5fb66e3180d94afe6f39c0bcdd
source_summary_hash: 2d621007a6a55b9116d19dac02861e1f046572417756c864de35d956c9703d41
generated_at: '2026-11-13T10:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: only admins and editors can commit feedback to permanent memory
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:04+00:00'
  input_hash: 26395ef977877e57cefd03ccc4dabf8b3141db1ed309c0918234dd3893d455bc
---

# Agents you can coach: how Asana builds human-agent teams with Claude

In an interview with Asana's product lead, the article describes integrating AI teammates into the Work Graph so they share task, project, and activity records with employees, with explicit roles, permissions, and an owner per agent. Per Asana, an agent's actual access is constrained by the triggerer's permissions; regular users' feedback affects only the current task, while only admins and editors can commit feedback to permanent memory. Cases include product Q&A, daily renewal-risk reports, and engineering cycle planning, with humans still deciding which tasks enter development.

## Practical use

A reference for designing multi-person collaborative agents, especially around permission constraints, shared-memory governance, work visibility, and boundaries for human decisions.

## Evidence and limitations

It is a company interview and internal-use case without independent security audits or quantified outcome comparisons. 'Training' in shared memory means feedback and memory management, not evidence of model-training effects.

[Source](https://claude.com/resources/articles/agents-you-can-coach-how-asana-builds-human-agent-teams-with-claude)
