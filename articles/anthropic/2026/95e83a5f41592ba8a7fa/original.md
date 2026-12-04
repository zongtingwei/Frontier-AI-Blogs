# Change effort and instructions partway through a long conversation

Source: https://claude.com/changelog/mid-conversation-effort-and-system-context

Three betas now give long conversations more control:

- Add a system message with `output_config.effort` inside messages to change effort for later turns while preserving the prompt cache.
- Set `clear_at` to `next_user_message` and a system message renders for the current turn only, then stays in history at no token cost.
- Set `thinking.display` to `updates` to get the short progress notes Claude writes between tool calls, so your users have something to read while an agent works.

The headers are `mid-conversation-output-config-2026-07-01`, `mid-conversation-system-clear-at-2026-08-21`, and `thinking-display-updates-2026-08-18`. Per-message effort works on Claude Fable 5.1, Claude Mythos 5.1, and Claude Opus 5 on the Claude API.
