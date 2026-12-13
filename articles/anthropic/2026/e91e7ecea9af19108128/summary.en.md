---
article_id: e91e7ecea9af19108128
source_content_hash: d22d22d926d191b278ade46f555a90d48e214ec63d12f555189e03edac0105cf
source_summary_hash: e350239fa97034682c57efdccd82451a6fc6727ba623c9011ca82d6720e5931e
generated_at: '2026-12-13T12:40:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the fleet saves me around 60 hours of work
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:58+00:00'
  input_hash: 149edbd2dbe57e7b1aed914c1758b9b67159527c8a42cbce23171b14e9e7cad6
---

# How an Anthropic BDR in Japan runs his day with Claude Managed Agents

An Anthropic Japan business development representative automates his daily sales workflow using Claude Managed Agents (beta) and Claude Tag. He first prototyped in Claude with skills, scheduled tasks, and shared folders, then migrated to Managed Agents. Six Japanese-named agents each have a role—lead assignment (Furiwake), lead qualification (Sabaki), email drafting (Henji), Salesforce opportunity updates (Shoudan), post-meeting follow-ups (Nokori), and a coordinator—and share a memory base to reuse human edits. Based on weekly logs, he estimates the fleet saves around 60 hours of manual work per week, shifting his role to reviewing items that need human judgment.

## Practical use

Shows a complete migration path from Claude prototyping to Managed Agents deployment, with concrete practices like shared memory, a credential vault, assigning Sonnet/Opus per task, and advisor strategies to cut costs—useful as a reference for building multi-agent automation workflows.

## Evidence and limitations

The efficiency figure is the author's self-reported estimate based on weekly logs converted from manual time, not a formal evaluation. Managed Agents was in beta at the time, and the workflow was tailored to his specific sales role, so results may vary by position and tool stack.

[Source](https://claude.com/resources/articles/how-an-anthropic-japan-business-development-representative-runs-his-day)
