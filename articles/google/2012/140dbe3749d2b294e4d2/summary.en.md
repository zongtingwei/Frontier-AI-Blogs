---
article_id: 140dbe3749d2b294e4d2
source_content_hash: 4a0b1fdfc6d027a887cfc36b58e49f913bcf15d33646806d42e89f460b55a494
source_summary_hash: 39916492f76eabffb4810d62a60314175af16a74afbc850aad6e09dec38c96b5
generated_at: '2026-11-16T12:57:43+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The login dialog for users who have enabled Single Sign On (SSO) login
  to Google Apps
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:57:43+00:00'
  input_hash: 764f371cd47c2edc8ae7d378e25d67f02fa07e16614c912d6936c27baba61bfb
---

# Simplified SSO Login in Google Apps Sync for Microsoft Outlook

The blog described a login interface update for Google Apps Sync for Microsoft Outlook. For users with Google Apps Single Sign On enabled but Google password login disabled, the dialog showed only one password entry option, and the authentication landing page redirected users back to the sync application more effectively.

## Practical use

This can reduce confusion for SSO users and shorten the path back to the Outlook synchronization application after authentication.

## Evidence and limitations

The update covers only login presentation and redirection behavior. It provides no additional details on identity-provider compatibility, error handling, or security mechanisms.

[Source](https://workspaceupdates.googleblog.com/2012/08/simplified-sso-login-screen-in-google.html)
