---
article_id: a37099812ae70ad31140
source_content_hash: 987f12855514ae9ede9c8cd62f6049685f6aced0297723e4338e58c9859f78b0
source_summary_hash: e6b13e1c2dcd99bae0b99bc271987651d95a828b75892804830d610694e5aabc
generated_at: '2026-11-16T11:34:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: These groups will be reclassified as external, but configured so that
  only admins can add external users
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:20+00:00'
  input_hash: 7f084aa917750c43e37ad7d10bf224ccea72250574abffec1e9fbc2b038c3e75
---

# Google Groups announces stricter internal and external membership classifications

The blog announced stricter Google Groups membership classifications: groups with “Allow members outside your organization” disabled would contain only organizational members, ending exceptions involving administrator additions, nested external groups, or existing external members. Affected groups already containing external members would automatically become external groups, with only administrators allowed to add external users. APIs created internal groups by default, and adding external members to them would produce errors after the change; the announcement recommended script updates and stated that enforcement would begin no earlier than May 15, 2026.

## Practical use

Provides migration guidance for administrators auditing groups with external members and automation scripts, including advance changes to target group settings through the Groups Settings API.

## Evidence and limitations

This was an announcement of a planned change for all Workspace customers, without confirmation of an actual launch date. Its scope included Groups and its use in Gmail, Chat, and Calendar, the Admin console, and related APIs; full change details were deferred to a separate linked document.

[Source](https://workspaceupdates.googleblog.com/2026/02/new-internal-and-external-membership-classifications.html)
