---
article_id: 0e1c66075aa340a57a79
source_content_hash: c66e8a0d5ccb6607b3e8caa4741e7da760e512cbcefda2cfe232dfff269fd0fd
source_summary_hash: ad1ebd5ab3e21cf85813054c17e742c83a6a4f8816c469ef71e25d5a267e49ec
generated_at: '2026-12-04T12:17:27+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Each time it fires, the agent starts a new session
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:28+00:00'
  input_hash: 413dbee4455237be898aae1a7f7c257a48c05a441408ff6e6c24b7889076e232
---

# Claude Managed Agents Support Scheduled Deployments

The changelog says a scheduled deployment ran a Claude Managed Agents agent on a cron schedule, starting a new session and completing its task each time it fired, so users did not need to build or host a scheduler; examples included nightly data syncs, weekly compliance scans, and daily digests. Deployments could be paused, resumed, or archived at any time and triggered for extra on-demand runs, and scheduled deployments were in public beta. The same release let vaults hold environment-variable credentials so agents could use CLIs, SDKs, and other services authenticated through environment variables.

## Practical use

This supports planning recurring agent tasks, extra on-demand runs, and centralized configuration of environment-variable credentials.

## Evidence and limitations

Scheduled deployments were in public beta, and the changelog does not specify cron precision, concurrency, failure retries, or credential-permission limits.

[Source](https://claude.com/changelog/managed-agents-scheduled-deployments)
