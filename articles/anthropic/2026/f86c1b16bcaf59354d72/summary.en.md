---
article_id: f86c1b16bcaf59354d72
source_content_hash: ab2f74abe3443b1f086841e23fd263d02e33bea6824bfb3424c638c172d5d29f
source_summary_hash: b291273e70d9e274100d755ce18b09b53585f48975239b629fedf76e9b5b3127
generated_at: '2026-12-04T12:16:44+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: With the `auto` permission policy, the server evaluates each agent
  or MCP tool call
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:44+00:00'
  input_hash: f138f279f3edcb50ed7cbb2c5b6ca2f33011bf2ee7f53735a52a4dad586d1afb
---

# Claude Managed Agents Add Automatic Tool-Call Permissions

The post announced that the `auto` permission policy let Claude Managed Agents continue routine work and pause when the server could not decide. The server evaluated each agent or MCP tool call and ran it, denied it, or paused for approval, while tool-use events reported how each call was evaluated. Version 1.32.0 of the `ant` CLI added `ant beta:sessions connect` for following a session live, sending messages, and allowing or denying waiting tool calls; `--web` opened the Console session viewer served locally.

## Practical use

It reduces manual intervention for routine calls while preserving approval controls and live terminal intervention for uncertain cases.

## Evidence and limitations

The policy did not automatically approve every call, and the session-connection command was beta; no evaluation of permission-decision accuracy was reported.

[Source](https://claude.com/changelog/managed-agents-auto-permission-policy)
