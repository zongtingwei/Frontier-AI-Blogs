# Thinking is always on in Claude Sonnet 5.6

Source: https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on

[Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking) can't be turned off on Claude Sonnet 5.6, which is a breaking change from Claude Sonnet 5.5. Requests that set `thinking.type` to `between_tools` return a 400 error on Sonnet 5.6.

If your app uses that setting, set `thinking.type` to `adaptive` before you switch to Sonnet 5.6. Claude then decides how much to reason before it answers. Thinking is billed as output tokens, so choose a lower [effort level](https://platform.claude.com/docs/en/build-with-claude/effort) with `output_config.effort` if you want to use fewer.
