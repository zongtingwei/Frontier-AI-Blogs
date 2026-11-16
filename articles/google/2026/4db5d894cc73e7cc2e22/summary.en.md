---
article_id: 4db5d894cc73e7cc2e22
source_content_hash: 1532fb568820ffea0d8243ebc616e31477eee3da2709294c03cd8d934d6c4034
source_summary_hash: 30d80ba894ced8be340b179be40d8e59b7f6b658cfdcd38c2f8076bfe162d969
generated_at: '2026-11-16T11:31:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Previously, this rule only triggered alerts when a super admin’s password
  was changed.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:05+00:00'
  input_hash: effd67a7f8ba24485e454b7117da0689efcaf91a59ddc89dfe154ccafc7b0a99
---

# Workspace password reset alerts expand to all administrator roles

The blog announced that the Alert Center password reset alert, previously limited to super administrators, would cover all administrator roles within an organization, expanding monitoring of changes to privileged accounts. The new rule was enabled by default and automatically replaced the old rule while preserving customized recipient settings, requiring no administrator action and introducing no end-user settings or impact; it covered all Workspace customers, with a gradual rollout starting June 22, 2026, taking up to 15 days to become visible.

## Practical use

Security operations teams can incorporate password resets for other administrator accounts into existing alert workflows while retaining their notification recipient configuration.

## Evidence and limitations

The source describes expanded alert coverage but provides no account compromise detection accuracy, measured response-time improvements, or evidence that unauthorized changes are prevented.

[Source](https://workspaceupdates.googleblog.com/2026/06/enhanced-security-monitoring-with-expanded-Admin-password-reset-alerts.html)
