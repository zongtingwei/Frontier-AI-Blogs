# Claude Managed Agents now supports dynamic workflows for large jobs

Source: https://claude.com/changelog/managed-agents-dynamic-workflows-beta

Claude Managed Agents now supports dynamic workflows, letting an agent take on work that comes in many pieces, such as a review of hundreds of documents.

The agent writes a program that sends many agents out in phases, then merges what they bring back. The server runs that program in the background as a workflow run.

Dynamic workflows are in beta on the Claude Platform under the `managed-agents-2026-04-01` header. Turn them on by setting the agent's `multiagent` field to

`{"type": "multiagent_20261001", "workflows": {"type": "enabled"}}`
and use the system prompt to tell the agent when to start a run.

Each run reports through `workflow_run.*` events on the session's event stream.
