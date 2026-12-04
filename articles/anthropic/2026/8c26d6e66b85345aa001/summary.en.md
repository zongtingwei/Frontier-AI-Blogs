---
article_id: 8c26d6e66b85345aa001
source_content_hash: 2779b6cda00bbeeec3b8a9ec9a37a96325d99c2823fc1e4bb34bfa02480bba70
source_summary_hash: ec004e38b933f1c519d79ed10b5a8d45bfef55e0cd215f60e9f933e9c91569bb
generated_at: '2026-12-04T12:16:17+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: With elicitation, a Model Context Protocol (MCP) server can stop partway
  through a call
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:17+00:00'
  input_hash: 6958ff7fee77d6edd1fd5f0943ada81065957121c7fe3bcc6b25f297b474953c
---

# MCP Elicitation Is Generally Available

The blog explains that elicitation lets a Model Context Protocol (MCP) server stop partway through a call to show a form or send a link, then resume where it left off. This allows users to approve steps such as a payment or data deletion. At the time, it was generally available in Claude and Claude Code on Pro, Max, and Ultra plans and rolling out to Team and Enterprise organizations, with supporting servers.

## Practical use

It adds explicit human approval before sensitive MCP operations and then continues the original call.

## Evidence and limitations

The server must support elicitation, and Team and Enterprise rollout was still in progress. In the Claude Code terminal, requests appear when sent by a server, and the elicitation request documentation explains how to answer them.

[Source](https://claude.com/changelog/mcp-elicitation)
