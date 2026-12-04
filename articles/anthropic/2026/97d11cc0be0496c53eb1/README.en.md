# Earlier Claude Security Version Retires and Projects Migrate

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

The blog announced that the earlier Claude Security version had retired and could no longer be opened or used to start scans. Most projects in Claude Enterprise organizations had moved automatically to the latest public-beta version, which scanned repositories as code changed. Some projects, including archived ones, were not moved. Findings were copied with their status, but scan history and schedules were not. Members with View all projects could now see moved projects that had been private. If a project arrived paused, its owner could select Resume scans. Resuming enabled continuous monitoring, and projects that previously had a schedule normally restarted it automatically; both were charged at token cost.

## Practical use

This provides a migration checklist for project status, findings, scan charges, webhook receivers, and API integrations, with unmoved projects requiring contact with the account team.

## Evidence and limitations

Not every project moved, and scan histories, schedules, organization-wide webhooks, and original API IDs were not preserved. Moved projects and findings received new API IDs. Webhooks other than Slack received a new signing secret and signature format; receivers checking signatures had to be updated or messages would be dropped. An organization owner needed to recreate organization-wide webhooks on the Webhooks page. The latest version remained in public beta.

[Source](https://claude.com/changelog/earlier-claude-security-version-retires)
