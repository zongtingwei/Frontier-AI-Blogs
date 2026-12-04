# The Compliance API returns Claude Tag sessions

Source: https://claude.com/changelog/compliance-api-claude-tag

What people hand to Claude in Slack can be part of the same compliance review as their chats and Cowork sessions. The Compliance API's remote session endpoints return transcripts of Claude Tag sessions started in Slack, in beta for Claude Enterprise organizations, including sessions on a self-hosted runner pool.

Use your existing [Compliance Access Key](https://claude.ai/admin-settings/api-access) with the `read:compliance_user_data` scope, with nothing else to turn on.

Sessions started by a mention belong to Claude's agent rather than a person, so a list filtered by `user_ids[]` leaves them out.
