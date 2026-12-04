# Claude Managed Agents can now run routine tool calls automatically

Source: https://claude.com/changelog/managed-agents-auto-permission-policy

Claude Managed Agents can now keep moving on routine work and pause when the server can't decide. With the `auto` permission policy, the server evaluates each agent or MCP tool call and runs it, denies it, or pauses for your approval, and tool use events report how each call was evaluated.

You can step in from your terminal too. Version 1.32.0 of the `ant` CLI adds `ant beta:sessions connect`, which follows a session live and lets you send messages and allow or deny waiting tool calls. Pass `--web` to open the Console's session viewer, served locally.
