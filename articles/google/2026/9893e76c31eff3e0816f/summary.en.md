---
article_id: 9893e76c31eff3e0816f
source_content_hash: 30dd97a5f7b71cba83d7915df93a97ade3031f77bbdc8276a6b284f4a6fb8438
source_summary_hash: c0a4a25cb5a08ee756e5a239f95b903f64a2e8d536721492596b9a681cf0b86a
generated_at: '2026-11-16T11:34:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: These guest accounts are also automatically placed in a dedicated "Workspace
  Guests" Organizational Unit
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:38+00:00'
  input_hash: e23273539aa1333dcf7ed9706105c7e1a7bdddbbe43c76a049ab6742ff56824d
---

# Google Workspace guest accounts: Invite external collaborators through Chat and centrally manage access

The blog announced guest accounts: when organization members invite external non-Workspace users through Chat direct messages or spaces, the system creates accounts within the host domain and automatically places them in a dedicated Workspace Guests organizational unit. Guests can collaborate in Chat, Drive, Docs, Slides, Sheets, and Meet; administrators can control invitations, manage account lifecycles, and configure security policies, while the organization retains ownership of collaboration data within its domain.

## Practical use

Useful for planning collaboration permissions for customers, vendors, and partners, particularly by reviewing external chat settings, invitation permissions enabled by default, and the guest organizational unit’s separate security policies.

## Evidence and limitations

The announced phased rollout covered Business and Enterprise Starter, Standard, and Plus editions. Guests cannot create or own new Drive files; collaboration with existing external Workspace users and personal Google accounts remains unchanged. The guest creation API was only announced for an open beta by May 2026; trusted-domain settings block collaboration with personal Google accounts, including those created using work email addresses.

[Source](https://workspaceupdates.googleblog.com/2026/03/introducing-guest-accounts.html)
