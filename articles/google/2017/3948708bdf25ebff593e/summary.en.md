---
article_id: 3948708bdf25ebff593e
source_content_hash: 61a99b12cdb81a6f22c942bd26300aa4d01a94b9dab320a29a5f176766fa3f02
source_summary_hash: 06bac743c59db4341be38320c55608d127e206570ba6de8dae8f34818e32dc71
generated_at: '2026-11-16T13:13:05+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When an event specified in a rule occurs on a device within your organization
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:06+00:00'
  input_hash: d8ef73e1db949f90dc1626dcf6424a641a9aa945cc0682f6765079536225912a
---

# G Suite Mobile Management Adds Automated Rules for Mobile Devices

The blog introduced device-event rules in G Suite Mobile Management. Administrators could define custom event conditions and actions, which Mobile Management would execute automatically when an event occurred. Examples included approving devices during enrollment, blocking corporate-data access after a specific app was installed, and choosing to block access or wipe the account when there were more than five failed screen-unlock attempts or suspicious activity. Custom rules had previously required scripts and APIs; the feature was available at the time only in G Suite Enterprise editions.

## Practical use

Administrators could automate repetitive mobile-device responses based on enrollment, app installation, failed unlock counts, or suspicious activity.

## Evidence and limitations

“Block access to/Account wipe” is presented in the source as alternative actions, not actions that must occur together. The feature was limited at the time to Enterprise editions and was rolled out gradually.

[Source](https://workspaceupdates.googleblog.com/2017/07/set-automated-rules-for-mobile-devices.html)
