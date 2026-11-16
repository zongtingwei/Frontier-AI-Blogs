---
article_id: 7035a4305d876d086677
source_content_hash: f5bcf5015fcbc13e389adb36b0a7ef5fff210384b35d03a607eedd6aa53d30f3
source_summary_hash: e2749877835f08c3738f84db8505312c4f8ff8aef108a416dda1b4c7123cf342
generated_at: '2026-11-16T11:39:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: GCDS will now comply with the conflicting accounts management settings
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:37+00:00'
  input_hash: b31c51b4d152ef57f65f5a1e49f8ddd96a81de321b6693fe53bdfc6aa50ca90b
---

# Google Cloud Directory Sync Now Follows Conflicting Account Management Settings

When Google Cloud Directory Sync (GCDS) encounters unmanaged accounts that conflict with accounts it is creating, it now follows the conflicting-account management settings configured in the Admin console. Depending on the administrator’s configuration, a user may be invited to transfer the account; if the request is not accepted, the administrator may replace the unmanaged account with a managed one, in which case the user receives a new @gmail.com address while retaining content in the unmanaged personal account.

## Practical use

This can reduce manual work when migrating users to business accounts and align directory-sync behavior with the organization’s existing policy.

## Evidence and limitations

The actual outcome depends on the administrator’s Admin console settings. The blog gives no migration success rate, duration, or compatibility information for all account types. The feature is available to all Google Workspace customers.

[Source](https://workspaceupdates.googleblog.com/2024/09/google-cloud-directory-sync-complies-with-conflicting-account-mgmt-settings.html)
