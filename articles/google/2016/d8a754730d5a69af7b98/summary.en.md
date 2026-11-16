---
article_id: d8a754730d5a69af7b98
source_content_hash: 2ca1539776cc3aec1b82b4950b0b24d07cb78db0c17c80d286ed0d153f4e7ff6
source_summary_hash: 47f89beaec7f293a53fb04e90a4a5e15ac70f24733a132b67be30bacc1025791
generated_at: '2026-11-16T12:54:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re introducing new Access Checker settings in the Admin console
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:39+00:00'
  input_hash: bb2200dd7376373d511f8f694dd9d6b522536ef9b3c04b4d22fb9dce527f6d32
---

# Google Drive Adds Admin Controls for File Sharing through Access Checker

Google introduced Access Checker settings in the Admin console so administrators can control the sharing options shown when users share files through Gmail links, comment mentions, protected ranges in Sheets, or Calendar invitations. Domains allowing external public sharing can choose among recipients only, recipients or their domain, or public access; domains prohibiting external public sharing can choose between recipients or their domain and recipients only. The available options are determined by the document owner’s domain policy, and sharing multiple files follows the least permissive applicable policy.

## Practical use

Administrators can constrain automatic sharing prompts to organizational policy, reducing the chance of accidental public exposure and applying the strictest rule consistently across cross-domain or multi-file sharing.

## Evidence and limitations

The feature requires domain-level administrator configuration. At launch, domains allowing external public sharing defaulted to the broadest option, while prohibiting domains defaulted to recipients or their domain. The announcement provides no data on reduced security incidents or changed user behavior.

[Source](https://workspaceupdates.googleblog.com/2016/01/increased-control-over-google-drive.html)
