---
article_id: c08c8947949025881e3e
source_content_hash: ee7bcac6cfafb41ba3b1786720bd2a143e8d79089c09460b271c8ee02f48038b
source_summary_hash: 43739977fdfa08bbe283ee5cb88e29661e44d296eb9d8b1e38581e2a2a620d8c
generated_at: '2026-11-13T10:46:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each Monday's send is archived in full, so I can pull up exactly
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: 955b9dd290ddc20d136d4541dba500fdbca87ec21b9ac9e18d85351875c570b9
---

# How an Anthropic field marketer uses Claude Code to send weekly personalized updates to every sales rep

Anthropic field marketing team member Adam Ward describes using Claude Code to turn manually compiled weekly reports into personalized Slack briefs for each sales rep, connecting to BigQuery via MCP and matching campaigns and content using CRM account ownership and Slack activity. The team piloted with ten people, gathered feedback, and gradually added rules such as forbidding fabricated links, verifying audience and industry, and reading table headers to confirm fields, before rolling out to more teams. Every send is fully archived, managers receive a team-level digest, and the process later runs without waiting for author approval.

## Practical use

Provides a reusable business automation method: write example outputs first and connect trusted data, then turn pilot user feedback into explicit rules, supported by version records and send archives.

## Evidence and limitations

This is a single self-reported internal case by an employee. The doubling of dinner event sign-ups within a week lacked a control analysis and cannot be attributed to the briefs alone; the process previously produced fabricated links and field-change issues, so results depend on data maintenance and ongoing checks.

[Source](https://claude.com/resources/articles/how-an-anthropic-field-marketer-uses-claude-code-to-send-weekly-personalized-updates-to-every-sales-rep)
