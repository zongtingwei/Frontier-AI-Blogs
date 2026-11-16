---
article_id: 70fc25f205b157df07b0
source_content_hash: b3d2fd565c7fc39f01c325b8e259500d473ec8c2eee3db9079f31b7f147ef17b
source_summary_hash: d58c08cef8e0606bf636393486e2ef04fabd7ad1854e58c7b6501deaf2deb1c1
generated_at: '2026-11-16T12:54:22+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: OAuth2 tokens issued for access to certain products will now be revoked
  when a user's password is changed
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:22+00:00'
  input_hash: 4f9b2b3066b56f943c3c70927e5b5669c0c82d4d15fdcfc183978eb952016dbb
---

# Automatic OAuth2 token revocation after password changes

The blog describes a security policy under which OAuth2 tokens for certain products would be revoked after a user or administrator changed a password, requiring devices and applications to authenticate again before accessing data. Examples of affected products included Gmail, Google Calendar, GASMO, and applications using certain Google APIs; all listed password-change methods could trigger revocation.

## Practical use

Useful for administrators assessing how scheduled password changes could affect mobile devices, sync clients, and API applications, and for planning reauthentication notices.

## Evidence and limitations

The post states that this launch was later cancelled for Google Apps customers in February 2016, with a revised launch announced on September 21, 2016. The affected scope depended on the Help Center endpoint and scope list, and no interruption rate was provided.

[Source](https://workspaceupdates.googleblog.com/2015/12/increased-account-security-via-oauth2.html)
