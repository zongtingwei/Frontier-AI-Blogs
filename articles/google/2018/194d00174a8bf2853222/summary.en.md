---
article_id: 194d00174a8bf2853222
source_content_hash: eb6721dac07f2e9f28f666cc77950a5fc6dbad546c1b582a24ace2079817d3ea
source_summary_hash: 841ad1e10f3a41594c8b9b2b0bb779aaaf8822d1f747cf8dfac3e301e5f669f0
generated_at: '2026-11-16T13:12:43+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Endpoint Verification collects information via Chrome extensions and
  native apps on users’ devices
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:12:43+00:00'
  input_hash: ec431beb98f20aba23feabd7d8fbb0d8908bfcf898998d374e34b9e70fa5f354
---

# New Desktop Device Reporting in the Admin Console

The blog introduces Endpoint Verification, which uses a Chrome extension and native apps required on Windows and macOS to collect device information and show administrators an inventory of desktops and laptops accessing corporate data, including screen lock, disk encryption, and operating-system version. After the extension is enabled, users must click “Agree” before their device information appears in the report; the feature supports ChromeOS, macOS, and Windows.

## Practical use

Helps administrators inventory endpoints accessing corporate data and review basic device-security states, with either centralized or individual installation.

## Evidence and limitations

Device information appears only after the required extension and app are installed and enabled and the user agrees. The announcement does not describe deeper security detection or risk-assessment capabilities.

[Source](https://workspaceupdates.googleblog.com/2018/06/new-desktop-device-reporting-in-admin.html)
