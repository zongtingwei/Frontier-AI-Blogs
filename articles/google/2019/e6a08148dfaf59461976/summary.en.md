---
article_id: e6a08148dfaf59461976
source_content_hash: bc32e7b28f964fd9ecac283e94a52274c37c91cd70e60c4379624efc4ef5eb0b
source_summary_hash: c332b1694e00e8b617436efa979b554dbdb2be39c6c86e80bea8a864c9e0e3c8
generated_at: '2026-11-16T12:49:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re now adding a diagnostics page for all admins to validate their
  MTA-STS configurations
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:28+00:00'
  input_hash: dffbc20bc6a442f26419f511ef8554a9047b65ef802c00a1364852c8fd8fa584
---

# Validate MTA-STS Configurations in the Admin Console

The blog introduces a diagnostics page in the Admin console for Gmail administrators to validate MTA-STS and TLS reporting configurations. If a domain is configured incorrectly, the page shows a suggested configuration to help set up MTA-STS; the feature is on by default, available to all G Suite editions, and requires no end-user action.

## Practical use

Useful for administrators checking domain email-transport security settings in Gmail advanced settings, locating configuration errors, and following the suggested MTA-STS setup.

## Evidence and limitations

The page validates configuration and provides suggestions; it does not by itself demonstrate complete email-security deployment or provide measured blocking effects or security benefits. The post describes the 2019 G Suite Admin console path and rollout scope.

[Source](https://workspaceupdates.googleblog.com/2019/10/validate-your-mta-sts-configurations.html)
