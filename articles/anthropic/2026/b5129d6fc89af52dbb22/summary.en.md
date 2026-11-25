---
article_id: b5129d6fc89af52dbb22
source_content_hash: a03364ea6aba77c1653e3b812476bd2f8cb5ec2697c3aeb846b821ce9810d7e6
source_summary_hash: 6b5b37028943e700fd36a21606721d0542063d46701e839fb125530c741a11e1
generated_at: '2026-11-25T00:47:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude can now review pull requests, fix them, and approve the ones
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:48:18+00:00'
  input_hash: 58c349f44c3d99833592449c3d4d02ece535d01169d867961ed2f03393a8a087
---

# Introducing Claude Ship

The post introduces Claude Ship (beta), composed of the generally available Code Review plus two beta components, PR Steward and Claude Approvals, covering review, fixes, and policy-based approval decisions per repository policy files. PR Steward handles failing CI, merge conflicts, and review feedback but does not approve or merge PRs. Developers can try it via the /ship command in Claude Code, and teams can configure review level, spend limits, and observe mode per repository; Anthropic reports its Claude Code team more than doubled merged PRs from June to September with regressions down over 40%.

## Practical use

Readers learn the division of labor among the three components, configuration options (repo-level review level, spend limits, observe mode), and billing, useful for evaluating automated PR workflows on GitHub repos. Eligible Claude Enterprise organizations can claim at least $10,000 in credits to be used within 30 days of claiming (claim deadline January 15, 2027).

## Evidence and limitations

PR Steward and Claude Approvals were beta at publication; the product supports only GitHub repos and is unavailable to organizations with Zero Data Retention, HIPAA configurations, or customer-managed encryption keys. The efficiency figures are Anthropic self-reported and limited to its own Claude Code team; Anthropic notes AI review may miss bugs or security vulnerabilities, and customer feedback is self-reported without independent verification.

[Source](https://claude.com/resources/articles/introducing-claude-ship)
