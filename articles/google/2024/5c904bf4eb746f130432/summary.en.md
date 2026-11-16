---
article_id: 5c904bf4eb746f130432
source_content_hash: 3bc3ea63871266b3698f1a9f37d2136156d804f6f08b71fd851d351821fa8e0e
source_summary_hash: 4fe4a953de768fc989d0215dce7c4ef96ef1f6c2d18feb2537e22cdb43077ccf
generated_at: '2026-11-16T12:45:03+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we are removing the “deprovisioned” state from the Admin console
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:03+00:00'
  input_hash: 09bdf2cbe1ad7b8328eba898ba743538ab778cfe927e103d0c904114ffd1f0f5
---

# Google Meet Hardware Will No Longer Display the “Deprovisioned” Status

The blog explains that the Admin console will remove the “deprovisioned” status for Google Meet hardware because the enrollment privilege introduced in 2021 can restrict who may enroll or re-enroll devices. Administrators will no longer see that status on the device-status page or filter by its labels. They can enable Require enrollment privilege under Google Meet hardware Service Settings to prevent unauthorized re-enrollment; end users need no action.

## Practical use

Administrators can use enrollment controls for re-enrollment instead of relying on the obsolete device-status label, simplifying device-status management.

## Evidence and limitations

The change was marked available immediately for all Google Workspace customers, but it changes status display and administration rather than automatically migrating registration workflows or authorization policies.

[Source](https://workspaceupdates.googleblog.com/2024/04/changes-to-deprovisioned-status-google-meet-hardware-devices.html)
