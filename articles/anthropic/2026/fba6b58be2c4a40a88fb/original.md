# Claude Code settings by group

Source: https://claude.com/changelog/claude-code-settings-by-group

Owners on Enterprise plans can now give each group its own Claude Code server-managed settings, instead of one organization-wide configuration. Groups come from your identity provider through SCIM, or you create them in the admin console.

Group-based Claude Code settings are generally available, except for organizations with HIPAA enabled. A group's model limits apply only in local sessions.

You rank the groups. Each member gets the whole configuration of their highest-ranked group, and configurations don't merge. Members in no group get the **Everyone else** configuration if you set one, and no server-managed settings if you don't.

Nothing changes until an Owner or Primary Owner switches to group-based configurations, and they can switch back. Before you switch, the **Check effective settings** tool shows what a member would receive. Start in [Claude Code managed settings](https://claude.ai/admin-settings/claude-code), and read [how group settings work](https://code.claude.com/docs/en/server-managed-settings#give-groups-different-settings).
