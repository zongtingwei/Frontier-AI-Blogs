---
article_id: 65a6288a1c23fec1b956
source_content_hash: 363906311a1469a2dc637ff1fb29d988f992f02b8a2d4db8d85d50f51c8a52f7
source_summary_hash: 333ec8b440038b1bca5c5ec4063b8d377a855e317cdd309b5d4db0b9b5167c94
generated_at: '2026-11-16T12:53:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Owing to this increased investment in security on iOS devices, we’re
  ending support for the in-app passcode feature
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:29+00:00'
  input_hash: 85ea8f1ad8d81f13d984ee099b8b44e20bb9de0ff370035358806641717eb73d
---

# Google Ends the In-App Passcode Feature for Drive and Other iOS Apps

The blog announces that Google will end support for the in-app passcode in the iOS versions of Google Drive, Docs, Sheets, and Slides for users signed in with G Suite accounts. Support ended on December 4, 2017, and the feature was scheduled to be removed from new versions no earlier than January 8, 2018; users would see a prompt to turn it off. Google recommended using Google Mobile Management and iOS MDM to enforce device passcodes and remotely wipe corporate data.

## Practical use

Admins could move from per-app passwords to device-level MDM, protecting mail, photos, contacts, Drive content, and other corporate data while controlling passcode policies and remote wiping.

## Evidence and limitations

The dates and feature status describe the historical G Suite rollout. The blog reports recommended controls and capabilities, not deployment outcomes or an independent security assessment.

[Source](https://workspaceupdates.googleblog.com/2017/10/turning-down-in-app-passcode-feature-in.html)
