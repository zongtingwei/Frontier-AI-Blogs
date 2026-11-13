---
article_id: ecdbe8dbd39277f4022c
source_content_hash: b4a9882d665cc84a50dae5a344ed208409d1560786fdb782032c8f20cba134b4
source_summary_hash: d10b7fd9fae505da6a4b664db55f0bfa63cbc856516e45e1bf54f5c9c456dcac
generated_at: '2026-11-13T10:47:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The agent never sees your key because the sandbox only holds a placeholder.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 6cf1930c78960fcb041f740e34171abbd9813b0f9d81e62f8e16d75bfd03f707
---

# New in Claude Managed Agents: run agents on a schedule and store environment variables in vaults

The article introduces two features then in public beta: scheduled deployments create new sessions on cron schedules to run tasks, with pause, resume, archive, and manual additional runs; vaults manage environment variables and credentials for agents calling authenticated tools. Officially, the sandbox only holds key placeholders, with real keys injected at the network boundary into requests for approved domains, and running sessions pick up updated values on their next call.

## Practical use

Useful for understanding managed implementations of recurring reports, log monitoring, and periodic retrieval, plus CLI credential access with domain restrictions and centralized updates.

## Evidence and limitations

The content reflects the public beta state at launch; the credential mechanism mainly suits CLIs sending keys via HTTP requests, and the customer cases lack independent security audits or unified performance benchmarks.

[Source](https://claude.com/resources/articles/whats-new-in-claude-managed-agents)
