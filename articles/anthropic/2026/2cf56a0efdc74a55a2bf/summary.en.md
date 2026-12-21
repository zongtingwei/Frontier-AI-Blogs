---
article_id: 2cf56a0efdc74a55a2bf
source_content_hash: 3bd9e2534a6b7d62a5923ff93d086204f72eea9f6b8c72c4002e63b11ffc2cb6
source_summary_hash: 3169b05720c17654d0189af6bc8db54664e1f9bc856a6f7bd4654575323eac3a
generated_at: '2026-12-21T01:48:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: review a branch and the branches it's stacked on in one run, with findings
  grouped by branch
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-21T01:48:57+00:00'
  input_hash: 57276a6771e80e9463350e6551af6ec38aebe161f1ec1bf66c4007ea953d0bd4
---

# Also shipped this week: December 14–18

This week's Claude Code updates include: selecting text with Shift+Left and opening links with Ctrl+] in fullscreen mode; a /desktop command to copy a session logged in via API key or Console account into Claude Desktop; /code-review --stack to review a branch and its stacked branches in one run with findings grouped by branch, and --comment to post findings to the corresponding branch's PR; and /diff displaying tabs grouped by repository. Admin-side additions include IdP login configuration via device management, restricting new sessions to shared cloud environments (Team/Enterprise), and pluginRedirects to migrate members to reviewed plugins in the managed marketplace. For third-party deployments (e.g., Amazon Bedrock), login can continue in the browser when the Microsoft Entra ID account agent is missing or fails.

## Practical use

Helps developers and organization admins quickly learn this week's new Claude Code, Claude Desktop, and Slack integration commands (such as /desktop, /code-review --stack, /cd) and admin settings (pluginRedirects, cloud environment restrictions), so they can decide whether to adopt them and how to configure them.

## Evidence and limitations

This is a changelog-style list that only names features and basic usage, without version numbers, release details, or effectiveness evaluations. Some features are limited to specific login methods (API key or Console account), specific plans (Team/Enterprise Owners), or third-party gateway deployment scenarios.

[Source](https://claude.com/changelog/also-shipped-december-14-2026)
