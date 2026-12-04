# Choose which websites a Claude Managed Agents agent can read

Source: https://claude.com/changelog/managed-agents-web-domains

You can now decide what a Claude Managed Agents agent reads on the web, by setting `allowed_domains` or `blocked_domains` on its `web_search` and `web_fetch` tools. Sessions in a self-hosted sandbox can attach memory stores too; the Python, TypeScript, and Go workers download each store into the sandbox and sync changes back.

To see where a session's time and money went, the [Console session viewer](https://platform.claude.com/sessions) has a timeline minimap, a transcript grouped by model request, and an **Inspector** panel for cost, raw events, per-tool statistics, and per-thread activity.
