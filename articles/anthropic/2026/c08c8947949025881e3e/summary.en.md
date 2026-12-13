---
article_id: c08c8947949025881e3e
source_content_hash: 30a360f4d8f61a81e7ee0ca47967aa87b90cae5a662ae69ffb14bd03a16e39cf
source_summary_hash: eb891a3b7ea5894dad1a567f41fd278a584b784395041fb61fb1a8dea9213cc3
generated_at: '2026-12-13T12:40:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we recently doubled registrations for an executive dinner in a week
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:58+00:00'
  input_hash: cc68589bd6150dff808d6edc2083c9a9ad01ced5063dcfa697a3f58b0e027bc5
---

# How an Anthropic field marketer uses Claude Code to send weekly personalized updates to every sales rep

Anthropic marketer Adam Ward uses Claude Code to turn weekly marketing information into personalized Slack briefs for each sales rep, connecting via MCP to BigQuery to pull HubSpot, Clay, and Salesforce data and match campaigns and content by sales territory and account. Each reminder rule came from sales feedback, such as bans on fabricating URLs and filtering campaigns by audience title; the system was piloted with a 10-person group before expanding to the full sales team and to BDR and customer service teams.

## Practical use

Offers a practical path for non-technical marketers to build automation with Claude Code: start from a repetitive manual task, specify requirements via natural language and transcribed recordings, pilot on a small group, turn every piece of feedback into a prompt rule, and use column validation to handle changes in table schemas.

## Evidence and limitations

The post reflects the author's personal experience and Anthropic's internal setup, relying on their own BigQuery data architecture. The doubled registrations (executive dinner registrations doubled in a week) is a company-reported result with no independent verification, and outcomes will vary by organization and data conditions.

[Source](https://claude.com/resources/articles/how-an-anthropic-field-marketer-uses-claude-code-to-send-weekly-personalized-updates-to-every-sales-rep)
