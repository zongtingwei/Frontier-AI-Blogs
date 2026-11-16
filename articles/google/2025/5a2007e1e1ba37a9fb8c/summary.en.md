---
article_id: 5a2007e1e1ba37a9fb8c
source_content_hash: d2acb1419cd7985b4eb0635e219d07309432926da7f6422b5930e56d1685df95
source_summary_hash: eb460967c3b40bfa9a6b3f527880bedc66653c40388f9d31eb9feeff50782e91
generated_at: '2026-11-16T11:34:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Recipients will receive a notification and can easily access the encrypted
  message via a guest account
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:39+00:00'
  input_hash: 0156e84a82fad85e756ada2215a48d804aecb04e595562a97ba784df16b753c9
---

# Gmail client-side encryption supports end-to-end encrypted email to any recipient

The blog described how Gmail client-side encryption users could then send end-to-end encrypted emails to any recipient, including those using other email providers. Recipients received a notification and accessed the encrypted content through a guest account without exchanging keys or using custom software; the gradual rollout began on September 30, 2025, with the feature off by default at the organizational administration level and configurable by organizational unit or group, but on by default for users with access to Gmail client-side encryption.

## Practical use

Provides deployment guidance for organizations exchanging encrypted information with external email addresses, clarifying the recipient access process and administrative enablement levels.

## Evidence and limitations

Availability was limited to Workspace Enterprise Plus with the Assured Controls add-on. This was a product announcement and provided no independent security audit, attack testing, or measured deployment effort.

[Source](https://workspaceupdates.googleblog.com/2025/10/send-gmail-end-to-end-encrypted-emails-in-gmail.html)
