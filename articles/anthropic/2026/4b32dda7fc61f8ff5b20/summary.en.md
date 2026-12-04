---
article_id: 4b32dda7fc61f8ff5b20
source_content_hash: 4a2392b40c130832dab039d1d4c7c00dbc094b2cbda4431d2a1f9b6f840be294
source_summary_hash: 206c7312fdd881fcf8901b852b0de61b46418d52f05901b5846d6ef7a5c92816
generated_at: '2026-12-04T12:16:18+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Background tasks are generally available on Pro, Max, and Ultra plans
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:18+00:00'
  input_hash: 450d1b2afdbe2e7e7811657572af1c7fe6360f5b692db9807e4d17d490fda335
---

# MCP Tools Can Start Background Tasks

The blog says that with a connector supporting tasks, an MCP tool call can start a long-running background task in new chats in the unified Claude experience and in Claude Code on the web, with Claude picking up the result when ready. At the time, background tasks were generally available on Pro, Max, and Ultra plans and rolling out to Team and Enterprise organizations.

## Practical use

It allows time-consuming operations to run in the background without blocking the current interaction while waiting, then delivers the result on completion.

## Evidence and limitations

The connector must support tasks. At the time, the feature did not work in some places, including project threads, incognito chats, and Claude Code cloud scheduled tasks, and rollout to Team and Enterprise was still in progress.

[Source](https://claude.com/changelog/background-mcp-tasks-come-to-claude-code-on-the-web)
