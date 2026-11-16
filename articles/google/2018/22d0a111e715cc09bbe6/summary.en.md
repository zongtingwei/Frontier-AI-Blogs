---
article_id: 22d0a111e715cc09bbe6
source_content_hash: f9908da127f323b7cbf91e72b0b0b4e39a00f2129267a9c4fa15ead801c65c41
source_summary_hash: 19b2e567fe274653de45062cff6cea2d66877e5e83b134ce6fa82de24fd075f3
generated_at: '2026-11-16T12:50:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Unless they explicitly state that they own the device personally, ownership
  will be auto-assigned to your organization
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:36+00:00'
  input_hash: 30d66a79ec1194e9f43a5afb443edd0b66453ae2db04b8bc5e2b5ccfd6370257
---

# Making Android Company-Owned Device Setup Easier

The blog described a new Android ownership prompt: when users first add a G Suite account to a new device, they are asked whether they personally own it; unless they explicitly choose personal ownership, ownership is assigned to the organization. It also said that company-owned devices and work profiles would by default allow installation of any app from managed Google Play, while administrators could restrict availability to whitelisted apps.

## Practical use

Reduces user effort during company-device enrollment and gives administrators centralized control over device ownership and app availability.

## Evidence and limitations

The change applied to new or recently factory-reset devices running Android 6.0 or later and rolled out gradually. It was available across G Suite and Cloud Identity Premium editions; administrators had to actively restrict managed Google Play apps if they did not want broad installation.

[Source](https://workspaceupdates.googleblog.com/2018/09/company-owned-android-devices-gsuite.html)
