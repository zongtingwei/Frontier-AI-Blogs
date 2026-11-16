---
article_id: c4ae98ef16b31d398c65
source_content_hash: 22bfc7305e1261af7f534be16f776c92cd67a9ec73f2e80f8c7cc63b5b5c43a9
source_summary_hash: dc6e4170c4886fb2f7bb48e54511fc419f3e88da23747ab646d6821e389e02cb
generated_at: '2026-11-16T12:56:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Remotely block the device and wipe the account specific offline content
  cache
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:56:07+00:00'
  input_hash: 3edea73206f7575e7c87a63e2543e7a68ee813c79ee999dee6fd80734924da43
---

# Admin visibility and control for Drive File Stream in device management

Announced at Google Cloud Next '19, the blog describes integrating Drive File Stream controls into Google's device management interface. Admins can see Drive File Stream status on devices (offline cache size, software version, last sync time, etc.), restrict use to company-owned devices, and remotely block a device and wipe its account-specific offline cache if lost or no longer authorized.

## Practical use

Admins can view and manage Drive File Stream information in the Devices section of the Admin console, configure manual device approvals, or block and wipe cache with a few clicks when a device is lost or no longer permitted.

## Evidence and limitations

Admin-facing only; the company-owned-device restriction was not yet available at announcement (a July 2019 update said it was still in development; a December 2019 update said it became available); by default devices can use Drive File Stream without approval, and the restriction setting is OFF by default.

[Source](https://workspaceupdates.googleblog.com/2019/04/control-drive-file-stream-wipe-cache.html)
