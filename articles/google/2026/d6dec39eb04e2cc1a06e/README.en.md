# Google Workspace ships MCP servers, CLI, standardized usage tiers, and admin policies

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

Google announced that Workspace MCP servers and an official Workspace CLI are generally available, giving AI agents a managed way to connect to Gmail, Drive, Docs, Sheets, and other apps; these differ from the traditional REST API to reduce token cost and latency. Two usage tiers are introduced — Standard (free limits) and Scaled (higher quotas) — with billing for usage exceeding the daily free allowance starting April 1, 2027, and AI agents required to access data via MCP rather than REST API from February 1, 2027. A Workspace AI Tools Addendum and admin controls (OAuth identification, human confirmation, DLP, audit logs) support organization-level governance of agent access.

## Practical use

Developers can use this to plan migration timelines from REST API to MCP, and admins can learn how to configure agent access, human-in-the-loop confirmation rules, and audit logs in the Admin console; projects exceeding Standard limits need to be marked as internal or moved to the Scaled tier before the deadline.

## Evidence and limitations

This summary is based only on the blog announcement; feature availability, quota figures, and enforcement dates should be confirmed against official documentation. Gmail, Drive, and Calendar come first, with tier changes for other data access mechanisms rolling out over the coming months.

[Source](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html)
