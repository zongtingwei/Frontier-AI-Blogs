---
article_id: eb8cb324896ea30ff48a
source_content_hash: abda566c28da391c5975ec2dcee037b6c2d1cafb26ddaf50cfa97081a5d6910f
source_summary_hash: 6e65256da68e436c80c2ef698fc83d8686e17e6cbf3ea00c529e77d121c7667a
generated_at: '2026-11-16T12:53:46+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: sync additional LDAP attributes into Custom User Fields
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:46+00:00'
  input_hash: db8fd7646c31ef384266590e1381692bbecc9ff32faba512d14e724028f5a261
---

# GADS 4.3.0 syncs additional LDAP attributes into Custom User Fields

The blog announces Google Apps Directory Sync (GADS) 4.3.0, which could sync additional LDAP attributes into Custom User Fields for SAML SSO or richer user profiles. An example is syncing an account ID from LDAP into a custom field for use in a SAML application; the release also fixed group permissions, City-field, and newline-containing group-description issues. Version 4.3.0 was later rolled back because of a bug, and version 4.3.2 was provided as the fix.

## Practical use

Administrators could populate custom fields from LDAP for SSO configuration while receiving the listed synchronization fixes.

## Evidence and limitations

The blog says version 4.3.0 was rolled back after launch; administrators should use version 4.3.2 from the download page. The feature requires the documented administrative setup.

[Source](https://workspaceupdates.googleblog.com/2016/06/google-apps-directory-sync-v430-sync.html)
