---
article_id: 1999e14239f6477db61e
source_content_hash: 335e545f035403a51a1c085e883ebfeedae8e5a7f9a296250f7ba9c2a7a97cb3
source_summary_hash: d5cfe368c332e46c8732e406637ef65e73071c93dff61e7485f01fab9f76ef97
generated_at: '2026-11-16T13:19:06+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Admins can already see which passwords in their domain are weak; enabling
  this setting will allow admins
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:19:06+00:00'
  input_hash: de78c76c1926101ef48e747e15d35adfb43e80b9e8c32cdd08c7ebf4d84d3d80
---

# Advanced Password Controls for Increased Security

The blog described stricter password policies available to G Suite administrators in Password management: forcing users with weak passwords to change them, choosing when password-length and strength requirements take effect, prompting users to change passwords after a specified number of days, and preventing reuse of old passwords. The strong-password requirement was off by default, while length and strength enforcement defaulted to the next password change; the blog recommended leaving periodic expiration at Never when uncertain and keeping password reuse disallowed.

## Practical use

Can be used to configure domain-wide password policies for weak passwords, password reuse, and enforcement timing, while consolidating minimum and maximum length settings in the Password management area.

## Evidence and limitations

These are configurable administrative controls, not measured evidence of improved security. The blog provides no attack-prevention data and does not establish a universal benefit for forced periodic password changes.

[Source](https://workspaceupdates.googleblog.com/2018/11/advanced-password-controls-for-gsuite.html)
