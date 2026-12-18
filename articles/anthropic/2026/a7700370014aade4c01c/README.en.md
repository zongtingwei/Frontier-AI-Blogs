# How the Claude Code Team Uses Artifacts

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-16

The Claude Code team divides Artifacts into two types: ephemeral artifacts serve short-term purposes such as meeting briefs, review intros, and prototypes (midputs) and are discarded after use; living artifacts, such as project trackers, standing dashboards, and review queues, stay current by pulling real-time data via connectors or updating periodically through scheduled tasks. The deciding question is how long an artifact will stay relevant. The post also suggests saving the prompt or layout of an ephemeral artifact before discarding it for reuse.

## Practical use

It gives concrete methods for distinguishing and maintaining the two artifact types: connectors let artifacts pull live data at each view (defaulting to the viewer's own connectors), scheduled tasks enable periodic updates, the default storage cap is 100MB, scheduled jobs should run in the cloud so they don't depend on a local machine, and ready-to-use prompt templates for creating artifacts are included.

## Evidence and limitations

The screenshots are illustrative and contain no real data; most features apply only to paid plans of Claude Code and the Claude web and desktop apps; scheduled tasks (formerly routines) were in research preview at the time of writing; the Cloud team's tracker-maintained-in-Claude-Tag workflow is self-reported.

[Source](https://claude.com/resources/articles/how-the-claude-code-team-uses-artifacts)
