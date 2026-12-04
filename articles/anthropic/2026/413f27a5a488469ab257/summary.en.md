---
article_id: 413f27a5a488469ab257
source_content_hash: b90ba072d2b67286aad62efebeecadc06e7e4c1f75ab1f5d0def9aef8e3dd4e2
source_summary_hash: 1b902f33b20401d3e9636de1e30539523ceff7874bf5e89e2adc5b7b0199928d
generated_at: '2026-12-04T12:16:36+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The agent writes a program that sends many agents out in phases
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:36+00:00'
  input_hash: 836848be8fb7ea2ad072e42e5a07898ba36ac94a5ca71b906313a997bc96de6a
---

# Claude Managed Agents Adds Beta Dynamic Workflows

The changelog describes dynamic workflows for jobs with many pieces, such as reviewing hundreds of documents. An agent writes a program that dispatches many agents in phases and merges their results, and the server executes that program in the background as a workflow run. The beta used the managed-agents-2026-04-01 header on the Claude Platform. Users enabled it by setting multiagent to {"type": "multiagent_20261001", "workflows": {"type": "enabled"}} and used the system prompt to specify when to start a run. Runs reported through workflow_run.* events on the session's event stream.

## Practical use

This can organize large, divisible jobs into phased multi-agent runs while exposing background execution and result aggregation through the session event stream.

## Evidence and limitations

Use required the beta header, explicit configuration, and system-prompt instructions for starting runs. The post described the mechanism but supplied no evaluation of quality, cost, speed, or reliability.

[Source](https://claude.com/changelog/managed-agents-dynamic-workflows-beta)
