---
article_id: ef04a8cd905c76502506
source_content_hash: 33ba3724b59bd0fa3dadd12bd6dc7b9af059010900a32b77b07288cf4644a16f
source_summary_hash: 045d078366b66da9cb7d0064aefafcd9bea9daca0a362c28cf9c55b9bcef8f16
generated_at: '2026-11-16T12:49:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: To ensure that copies of all sent or received messages in your domain
  are stored in the associated users' Gmail mailboxes
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:26+00:00'
  input_hash: 2790c29456ec30f1a9b5f4656471ee84bbc41a291689c8b3541b6472837878c1
---

# Ensuring Google Vault Captures All Domain Emails

The blog reminds administrators to enable comprehensive mail storage because the setting is off by default. When enabled, copies of messages sent or received in the domain are stored in users' Gmail mailboxes, so Vault retention policies, holds, searches, and exports include them, including messages sent by Calendar, Drive, and other G Suite services; end users need no action.

## Practical use

Useful for G Suite administrators who need complete email retention, compliance search, or export coverage; the setting can be enabled and checked by organizational unit in the Admin console.

## Evidence and limitations

This describes a G Suite setting from a 2019 blog. Comprehensive mail storage is off by default, and Vault is limited to the listed G Suite editions or add-on licenses. A Calendar “Email Guests” message is not stored when the user does not send a copy to themselves and comprehensive mail storage is disabled.

[Source](https://workspaceupdates.googleblog.com/2019/10/gmail-vault-comprehensive-mail-storage.html)
