# Claude Opus 5

Source: https://claude.com/changelog/claude-opus-5

Claude Opus 5 (`claude-opus-5`) is thoughtful and proactive, and it gets close to the frontier intelligence of Claude Fable 5 for half the price.

At $5 per million input tokens and $25 per million output tokens, it costs the same as Claude Opus 4.8. It is the new default model on Claude Max and the strongest model on Claude Pro.

For developers:

- A 1M token context window, which is both the default and the maximum, and 128K max output tokens.
- Thinking is on by default and can be turned off only up to effort `high`. At `xhigh` or `max`, `thinking: {"type": "disabled"}` fails with a 400 error, which breaks code written for Opus 4.8.
- Effort is the main control, with the full ladder of `low`, `medium`, `high`, `xhigh`, and `max`.

You can use Opus 5 on the Claude API, Claude Platform on AWS, Claude in Amazon Bedrock, Claude on Google Cloud, and Claude in Microsoft Foundry.
