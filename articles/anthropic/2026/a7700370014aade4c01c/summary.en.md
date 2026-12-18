---
article_id: a7700370014aade4c01c
source_content_hash: 7ff1d6313e41f1a2a3b5ef8488edec87bda51863bc636ca0e800a967ee5b83b2
source_summary_hash: 4628bf94e62a08c70a85349c04ca2008b21576ebe5ca9c31538d723329c041b7
generated_at: '2026-12-18T01:58:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: ask how long it will stay relevant. A living artifact, one a team depends
  on
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:56+00:00'
  input_hash: 0b42bd88f28cf4ac82a541a99e5c15ed229902ae2dded7fdfd245172afa2ae9c
---

# How the Claude Code Team Uses Artifacts

The Claude Code team divides Artifacts into two types: ephemeral artifacts serve short-term purposes such as meeting briefs, review intros, and prototypes (midputs) and are discarded after use; living artifacts, such as project trackers, standing dashboards, and review queues, stay current by pulling real-time data via connectors or updating periodically through scheduled tasks. The deciding question is how long an artifact will stay relevant. The post also suggests saving the prompt or layout of an ephemeral artifact before discarding it for reuse.

## Practical use

It gives concrete methods for distinguishing and maintaining the two artifact types: connectors let artifacts pull live data at each view (defaulting to the viewer's own connectors), scheduled tasks enable periodic updates, the default storage cap is 100MB, scheduled jobs should run in the cloud so they don't depend on a local machine, and ready-to-use prompt templates for creating artifacts are included.

## Evidence and limitations

The screenshots are illustrative and contain no real data; most features apply only to paid plans of Claude Code and the Claude web and desktop apps; scheduled tasks (formerly routines) were in research preview at the time of writing; the Cloud team's tracker-maintained-in-Claude-Tag workflow is self-reported.

[Source](https://claude.com/resources/articles/how-the-claude-code-team-uses-artifacts)
