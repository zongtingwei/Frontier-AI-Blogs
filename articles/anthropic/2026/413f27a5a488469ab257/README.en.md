# Claude Managed Agents Adds Beta Dynamic Workflows

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-09

The changelog describes dynamic workflows for jobs with many pieces, such as reviewing hundreds of documents. An agent writes a program that dispatches many agents in phases and merges their results, and the server executes that program in the background as a workflow run. The beta used the managed-agents-2026-04-01 header on the Claude Platform. Users enabled it by setting multiagent to {"type": "multiagent_20261001", "workflows": {"type": "enabled"}} and used the system prompt to specify when to start a run. Runs reported through workflow_run.* events on the session's event stream.

## Practical use

This can organize large, divisible jobs into phased multi-agent runs while exposing background execution and result aggregation through the session event stream.

## Evidence and limitations

Use required the beta header, explicit configuration, and system-prompt instructions for starting runs. The post described the mechanism but supplied no evaluation of quality, cost, speed, or reliability.

[Source](https://claude.com/changelog/managed-agents-dynamic-workflows-beta)
