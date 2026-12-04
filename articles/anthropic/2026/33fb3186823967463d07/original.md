# Claude Tag API is now available to manage Slack settings from code

Source: https://claude.com/changelog/claude-tag-api

You can now manage Claude Tag from your own systems with the Claude Tag API. Turn Claude on channel by channel from an approval workflow, keep your configuration in version control, or audit what applies in every Slack channel, including where each setting comes from.

The `/v1/organizations/claude_tag/` endpoints are in beta for Claude Enterprise, with the `experimental-claude-tag-2026-10-21` header. Your Primary Owner creates an [Admin API key](https://claude.ai/admin-settings/api-access) in claude.ai with the `read:claude_tag` or `write:claude_tag` scope. It isn't currently available to Claude Console organizations.
