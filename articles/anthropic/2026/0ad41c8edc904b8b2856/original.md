# The experimental advisor in Claude Code turns off in January

Source: https://claude.com/changelog/claude-code-advisor-turns-off-by-default

Starting January 5, 2027, the experimental [advisor](https://code.claude.com/docs/en/advisor) feature turns off in the Claude Code CLI, Claude Desktop, and VS Code when you use Claude Code through Anthropic's own API and apps, except Claude Enterprise in AWS Marketplace.

Models have become much more capable since we introduced the advisor, so most tasks no longer need a second model's input. If you still want a second opinion from a stronger model, you can ask Claude to use a subagent with that model.

For now, you can turn the advisor back on with an environment variable. When it's on, advisor calls count toward your plan's usage limits or are billed, depending on your plan and the advisor model.
