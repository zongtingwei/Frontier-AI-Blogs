---
article_id: 6c2ee849c95a563f072e
source_content_hash: 68cd45588f962dd832d596fe4109bb2b61e43514242bbeae0d9ebcd9e3833f17
source_summary_hash: 27ffc87afb9bf6f3ef3d3d2c2224795063e07ff1569ee04cca6b7fa20eeb1a7a
generated_at: '2026-11-16T12:53:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: After February 6, if we still detect abuse after 24 hours
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:39+00:00'
  input_hash: 4780f74e06d5d4cd199d041636786031513ac181014bddfa3a4e94a671baa76d
---

# Protecting Domain Email Reputation with Automatic Suspensions for SMTP Relay Abuse

Google announced that after February 6, if abuse of SMTP relay to send spam or malicious email continued for 24 hours after notification, the flagged user would automatically be suspended from sending messages to protect the domain’s email reputation. Super administrators would receive affected-user lists, investigation steps, and remediation guidance, and could re-enable accounts in the Admin console after identifying the spam source.

## Practical use

Domain administrators could use this process to handle SMTP abuse, identify affected accounts, and reduce damage to domain reputation.

## Evidence and limitations

The blog describes a 2017 G Suite suspension and notification process; it gives no false-positive rate, recovery time, or later policy changes.

[Source](https://workspaceupdates.googleblog.com/2017/01/protecting-your-domain-reputation-from-smtp-relay-abuse.html)
