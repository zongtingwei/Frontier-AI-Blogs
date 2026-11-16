---
article_id: 548481cfadde2f225113
source_content_hash: d3ca3f3eefd18a61738fa324d5fc56271914a8b5d21a2f0a6bdfa8a33fa6547c
source_summary_hash: 6375d20c62342828e20b51fd9807ec61534fb4fe09ecdb72c638c81f7e59594d
generated_at: '2026-11-16T11:42:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Beginning today, admins can migrate encrypted emails from other services
  like Microsoft 365, Microsoft Exchange, or Virtu
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:28+00:00'
  input_hash: e9284bcaa71f92769dd3000a4df9c92264383340f67d5cfd02f466937ecbdf24
---

# Securely Migrate Existing Encrypted Messages to Gmail CSE

Administrators can migrate encrypted emails from Microsoft 365, Microsoft Exchange, or Virtru into Gmail client-side encryption (CSE) using the S/MIME format. The process supports imported S/MIME messages, a Virtru utility for encrypting plain-text Vault or Takeout archives, and bulk import of other plain-text email archives as S/MIME; the utility supports Windows, Mac, Linux, PST, and Mbox.

## Practical use

Useful for organizations consolidating sensitive mail archives while retaining S/MIME messages and fitting the migration into Gmail CSE privacy and compliance workflows.

## Evidence and limitations

The feature was limited to Enterprise Plus, Education Standard, and Education Plus. For Microsoft 365 or Exchange migration, certificates had to match those in Microsoft, and Gmail API, Gmail CSE, and the corresponding certificates had to be configured first. Web and Android were available at the time; iOS was still in extended rollout.

[Source](https://workspaceupdates.googleblog.com/2024/03/migrate-existingencrypted-messages-to-Gmail-CSE.html)
