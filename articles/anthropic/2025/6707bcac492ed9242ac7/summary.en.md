---
article_id: 6707bcac492ed9242ac7
source_content_hash: cee4b8de720fe8eb1a316cab2658525548755f2b5856a0fab187b61dce6b8850
source_summary_hash: 073f3adccbb1eb073150b1319a572e38e81d14ad0540e7c00f4beffb71a53929
generated_at: '2026-12-13T12:42:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Today we're introducing automated security reviews in Claude Code.
  Using our GitHub Actions integration and a new /security-review command
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:46+00:00'
  input_hash: ea95a3d712712414f635dfa1783b3849daa74edaecd5d239efc14ca67943eade
---

# Automate security reviews with Claude Code

Claude Code adds two security review features: a /security-review terminal command that scans for SQL injection, XSS, auth flaws, insecure data handling, and dependency vulnerabilities before commits, with fix implementation; and a GitHub Action that automatically reviews changes on each new pull request, supports custom rules to filter false positives, and comments inline in the PR. Anthropic reports that the Action has found and fixed a DNS rebinding remote code execution vulnerability and an SSRF vulnerability in its internal code.

## Practical use

Developers can learn how to run ad-hoc security analysis before commits and integrate automated security reviews into CI/CD and PR workflows; configuration steps are in the official documentation.

## Evidence and limitations

Both features were available to all Claude Code users at publication; detection capability and false-positive rates rest on company-reported cases with no independent evaluation data.

[Source](https://claude.com/resources/articles/automate-security-reviews-with-claude-code)
