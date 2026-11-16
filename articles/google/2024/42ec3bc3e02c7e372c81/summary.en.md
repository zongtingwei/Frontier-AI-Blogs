---
article_id: 42ec3bc3e02c7e372c81
source_content_hash: ab0314e54e6e1d4e2ce2adb859fb028b61274891045766ae4d20e8c5aa0c4590
source_summary_hash: 484a84b7bc1db85a068a31c5c26d26b270397f9bb8b8484804975dbebb7630de
generated_at: '2026-11-16T11:39:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: DLP policies for form content in Google Forms is now generally available
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:54+00:00'
  input_hash: f5b01519a7e75c2bded3ef4393d177c91d1d9adda30519ff673f5165e67eead7
---

# Data Loss Prevention for Google Forms Content

The blog announces general availability of DLP policies for Google Forms content. Based on administrator rules, the system checks questions, titles, descriptions, and answer options and can block people outside the organization from viewing or responding to forms containing sensitive content; it does not inspect responses submitted to external forms. Administrators can exclude groups, organizational units, or specific forms from checks.

## Practical use

Organizations can screen forms before external sharing to reduce accidental disclosure through questions or answer choices.

## Evidence and limitations

DLP does not inspect submitted responses to external forms, and blocking depends on the configured rules and scope. The blog provides no false-positive, blocking-volume, or measured leakage-reduction data.

[Source](https://workspaceupdates.googleblog.com/2024/07/adding-dlp-to-google-forms.html)
