# Forked subagents in Claude Code now start out knowing your conversation

Source: https://claude.com/changelog/claude-code-subagent-forking

A subagent in Claude Code can now start out knowing what you've already discussed. Forking is on by default: a subagent started with `subagent_type: "fork"` inherits the full conversation and its prompt cache, instead of starting from a blank context.

In interactive sessions, agent spawns that aren't teammates also run in the background by default, so you can keep working while they go.
