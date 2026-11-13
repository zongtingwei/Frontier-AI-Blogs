---
article_id: 6707bcac492ed9242ac7
source_content_hash: 4889b0d2b2eaf25c7168fd97f67e6200349332199f3e9737d5a9b69dde1a2fb8
source_summary_hash: 4451481d00eb5c764139406a00f8c1fdd1e7a8c8727b800415c0a07468f332a2
generated_at: '2026-11-13T10:52:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The new /security-review command lets you run ad-hoc security analyses
  from your terminal before committing code.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: a9352044e406931b975bda7708f98ffc8b31bf213f30bd345e17ab6163ab7a56
---

# Automate security reviews with Claude Code

The article describes the then-new Claude Code security review feature: developers can run /security-review in the terminal to check for potential vulnerabilities, or use GitHub Actions to automatically review new pull requests with fix suggestions. Checks cover injection, permissions, data handling, and dependency risks, with customizable false-positive filtering; Anthropic self-reported using it to find and fix a DNS-rebinding-related remote code execution vulnerability and an SSRF vulnerability.

## Practical use

Provides a concrete path for teams to embed security checks into pre-commit workflows and CI/CD, showing how customizable rules combine with automated fix assistance.

## Evidence and limitations

The effectiveness claims come from Anthropic's internal cases; detection rates, false-positive rates, and independent controlled evaluations are not provided, so full vulnerability coverage cannot be guaranteed.

[Source](https://claude.com/resources/articles/automate-security-reviews-with-claude-code)
