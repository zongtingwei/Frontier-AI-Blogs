# Group-Based Settings for Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-10

The changelog announced that Owners on Enterprise plans could assign each group its own server-managed Claude Code settings instead of using one organization-wide configuration. Groups could come from an identity provider through SCIM or be created in the admin console. Administrators ranked groups, and each member received the entire configuration of their highest-ranked group without merging configurations. Members in no group received the Everyone else configuration if one was set, or no server-managed settings otherwise. An Owner or Primary Owner could switch to group-based configurations and switch back; before switching, the Check effective settings tool showed what a member would receive. Configuration began in Claude Code managed settings, with documentation explaining group settings.

## Practical use

This supports team-specific model and tool policies and lets administrators inspect each member's complete effective configuration before changing modes.

## Evidence and limitations

Group-based settings were generally available except for organizations with HIPAA enabled, and a group's model limits applied only in local sessions. Nothing changed until an authorized owner switched modes; the post did not assess administrative outcomes.

[Source](https://claude.com/changelog/claude-code-settings-by-group)
