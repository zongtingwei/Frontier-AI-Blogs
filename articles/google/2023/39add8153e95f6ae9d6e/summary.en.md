---
article_id: 39add8153e95f6ae9d6e
source_content_hash: 1b03d6d394da0d908ccf11373272b0a27a15a58d89370649081f101107189276
source_summary_hash: b45718aab150cce28f3b153343f70ab4c6eae2578858adbb721c68735d2dcca5
generated_at: '2026-11-16T11:43:38+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When these actions are taken, Google will evaluate the session attempting
  the action
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:39+00:00'
  input_hash: 1c01ee6481655a490d6d9299bf451c3f4e9fca9ef23886a382641b5215dc2b60
---

# Stronger Identity Verification for Sensitive Gmail Actions

The blog describes additional protection for creating, editing, or importing filters, adding forwarding addresses, and enabling IMAP in Gmail. Google evaluates the session performing the action and presents a “Verify it’s you” challenge when it appears risky. A second trusted factor can confirm the action; a failed or incomplete challenge triggers a “Critical security alert” on trusted devices.

## Practical use

Useful for reducing unauthorized changes to mailbox rules, forwarding, and IMAP settings, and for understanding when security challenges may appear.

## Evidence and limitations

The feature supports actions within Google products for users who use Google as their identity provider; SAML users were not supported at the time. The post records a rollout pause on September 8, 2023 and resumption on September 28, but does not explain the risk-scoring rules.

[Source](https://workspaceupdates.googleblog.com/2023/08/stronger-protections-for-sensitive-gmail-actions.html)
