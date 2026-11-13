# How an Anthropic field marketer uses Claude Code to send weekly personalized updates to every sales rep

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-24

Anthropic field marketing team member Adam Ward describes using Claude Code to turn manually compiled weekly reports into personalized Slack briefs for each sales rep, connecting to BigQuery via MCP and matching campaigns and content using CRM account ownership and Slack activity. The team piloted with ten people, gathered feedback, and gradually added rules such as forbidding fabricated links, verifying audience and industry, and reading table headers to confirm fields, before rolling out to more teams. Every send is fully archived, managers receive a team-level digest, and the process later runs without waiting for author approval.

## Practical use

Provides a reusable business automation method: write example outputs first and connect trusted data, then turn pilot user feedback into explicit rules, supported by version records and send archives.

## Evidence and limitations

This is a single self-reported internal case by an employee. The doubling of dinner event sign-ups within a week lacked a control analysis and cannot be attributed to the briefs alone; the process previously produced fabricated links and field-change issues, so results depend on data maintenance and ongoing checks.

[Source](https://claude.com/resources/articles/how-an-anthropic-field-marketer-uses-claude-code-to-send-weekly-personalized-updates-to-every-sales-rep)
