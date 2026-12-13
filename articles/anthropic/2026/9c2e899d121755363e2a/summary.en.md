---
article_id: 9c2e899d121755363e2a
source_content_hash: 914f8782719bba067f5ce4c75c3d808f6c668833228d4820fc05697d4f66c5d6
source_summary_hash: 587c7f2239199f741e335701fb42818eceb64c9385a69d84a2f9362176848909
generated_at: '2026-12-13T12:40:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: keeps up with your repositories as code changes, tracks findings until
  they’re fixed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:54+00:00'
  input_hash: b7cf0e71acf33da2ccb7a34e4ef797ffe19fc508d623fe97aee9aaeb743ff38f
---

# Claude Security now scans continuously and tracks fixes

The Claude Security public beta adds continuous scanning: after connecting Git repositories like GitHub or GitLab, it runs a baseline scan and then periodically scans code changes by risk and complexity. When fix commits are merged, findings are automatically marked as fixed and reopened if the issue recurs. Projects support knowledge bases and editable threat models for adjusting severity ratings and attack paths, plus API, Webhook, and MCP connectors (Claude.ai and Claude Code) and role-based access control.

## Practical use

Helps security teams evaluate enterprise code scanning by understanding continuous scanning, fix-status tracking, threat model customization, and API/MCP integration for project-level setup.

## Evidence and limitations

Content is from Anthropic's official blog and customer testimonials, so it is promotional; vulnerability counts and enterprise feedback are not independently verified, and features are in public beta with terms subject to the official help center. The beta is open to Claude Enterprise customers, who reportedly found over one million vulnerabilities across thousands of organizations, with $25,000/month in free usage for two months until December 31, 2026.

[Source](https://claude.com/resources/articles/claude-security-now-scans-continuously-and-tracks-fixes)
