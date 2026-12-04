---
article_id: 97d11cc0be0496c53eb1
source_content_hash: 87f4d7bbac77fcf307527ed7788e70ed3edbc4bc443164061d13f9af3ad9e2ff
source_summary_hash: 1293509ebf8b154ce5508539423c7ede2a32dba4809b76efc5a2375d2780100a
generated_at: '2026-12-04T12:15:59+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Most projects in Claude Enterprise organizations have moved automatically
  to the latest version
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:00+00:00'
  input_hash: 2b08da42cf4b733aff42191ee70f2d10221e4f322866aea1fd3410e4368c4185
---

# Earlier Claude Security Version Retires and Projects Migrate

The blog announced that the earlier Claude Security version had retired and could no longer be opened or used to start scans. Most projects in Claude Enterprise organizations had moved automatically to the latest public-beta version, which scanned repositories as code changed. Some projects, including archived ones, were not moved. Findings were copied with their status, but scan history and schedules were not. Members with View all projects could now see moved projects that had been private. If a project arrived paused, its owner could select Resume scans. Resuming enabled continuous monitoring, and projects that previously had a schedule normally restarted it automatically; both were charged at token cost.

## Practical use

This provides a migration checklist for project status, findings, scan charges, webhook receivers, and API integrations, with unmoved projects requiring contact with the account team.

## Evidence and limitations

Not every project moved, and scan histories, schedules, organization-wide webhooks, and original API IDs were not preserved. Moved projects and findings received new API IDs. Webhooks other than Slack received a new signing secret and signature format; receivers checking signatures had to be updated or messages would be dropped. An organization owner needed to recreate organization-wide webhooks on the Webhooks page. The latest version remained in public beta.

[Source](https://claude.com/changelog/earlier-claude-security-version-retires)
