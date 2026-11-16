---
article_id: ad1141c55d7f8a7698c8
source_content_hash: 92aac8299de4d925817adf3e7d8a64234111e014df24fd259bdff79851490b34
source_summary_hash: 61bbb01feb92112333909c4a763f3e8b80af4b1f4f3f95d0ae07cf262fbe45e4
generated_at: '2026-11-16T11:33:44+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: First, installers with only the “Enroll Google Meet hardware” privilege
  enroll the device with video calling turned off.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:45+00:00'
  input_hash: 5950d48a4af33c45232025cbece1f12702a87931d7467858bf7d16bc9cd236e0
---

# Google Meet hardware adds video calling controls and a default enrollment policy

The blog introduced a device-level video calling toggle in the Admin console for Meet hardware and separated Calendar into its own setting; admins could also define the initial calling state for newly enrolled devices, with ON remaining the default. The feature supported two-stage deployment: installers with enrollment privileges could register devices with calling disabled, and admins with device management privileges could enable it later in a secure environment; newly enrolled devices with calling disabled would display their serial number or name and a short URL.

## Practical use

Useful for large-scale or third-party hardware installations that need to separate device enrollment from permission to join meetings.

## Evidence and limitations

The feature was intended for all Workspace customers with Meet hardware, with a gradual rollout starting February 11, 2026, and visibility taking up to 15 days. The source provided no security effectiveness testing, and calling remained enabled by default for new devices unless admins configured a different policy.

[Source](https://workspaceupdates.googleblog.com/2026/02/control-if-new-meet-hardware-join-calls.html)
