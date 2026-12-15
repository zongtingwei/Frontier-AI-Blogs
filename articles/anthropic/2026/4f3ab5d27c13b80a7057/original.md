# Enterprise organizations can now delete Claude Tag sessions

Source: https://claude.com/changelog/delete-claude-tag-sessions

Enterprise organizations can now delete Claude Tag sessions, along with their transcripts, so they keep only what they need. Set **Retention period for Claude Tag sessions** in [**Organization settings > Data and privacy**](https://claude.ai/admin-settings/data-privacy-controls), and the setting can delete sessions that stay inactive longer than that period.

To delete a single session started in Slack, send a `DELETE` request with its ID to the beta [Compliance API](https://platform.claude.com/docs/en/manage-claude/compliance-api-access) endpoint.

Deleting a Claude Tag session stops any work still running in it, you lose any output that isn't saved yet, and you can't restore the session.
