---
article_id: 8ec59942597c02ebbaad
source_content_hash: db233c67905c05516d9ce15c38e2488de726fc63c03b3ee72a14bde24bbb7e27
source_summary_hash: 373b01370619872ec44b569a28834076705bf103bcd3c95aa1fa40d0b1382668
generated_at: '2026-11-16T11:35:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This is helpful when admins need to sync their groups from an external
  source
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:36+00:00'
  input_hash: b53d1410e7d03a4598d890661f77047283d5249381dbe9babccadafd5eef1195
---

# Google Groups locking becomes generally available to restrict sensitive changes

The blog announced general availability of the Google Groups “Locked” label, which restricts changes to group names, email addresses, memberships, and roles to help administrators reduce inconsistencies when synchronizing groups through external systems such as Entra ID. Locking restricts end users, including group owners and managers, by default, while designated administrators can still make changes; administrators can further restrict permissions through conditional Group Editor roles and lock groups through the Admin console or Cloud Identity Groups API.

## Practical use

Useful for planning change permissions for groups synchronized with external identity systems and for sensitive groups, distinguishing ordinary group administration from administration of locked groups.

## Evidence and limitations

Locking does not affect access or content moderation settings or prevent membership removals under existing expiry rules. At the time, availability covered Enterprise Standard and Plus, Enterprise Essentials Plus, Education Standard and Plus, and Cloud Identity Premium.

[Source](https://workspaceupdates.googleblog.com/2025/06/locked-google-groups-generally-available.html)
