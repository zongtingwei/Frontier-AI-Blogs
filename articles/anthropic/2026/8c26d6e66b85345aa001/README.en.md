# MCP Elicitation Is Generally Available

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

The blog explains that elicitation lets a Model Context Protocol (MCP) server stop partway through a call to show a form or send a link, then resume where it left off. This allows users to approve steps such as a payment or data deletion. At the time, it was generally available in Claude and Claude Code on Pro, Max, and Ultra plans and rolling out to Team and Enterprise organizations, with supporting servers.

## Practical use

It adds explicit human approval before sensitive MCP operations and then continues the original call.

## Evidence and limitations

The server must support elicitation, and Team and Enterprise rollout was still in progress. In the Claude Code terminal, requests appear when sent by a server, and the elicitation request documentation explains how to answer them.

[Source](https://claude.com/changelog/mcp-elicitation)
