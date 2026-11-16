---
article_id: 3dfed182dc1515a161f8
source_content_hash: 98b55949b9c329cd753458edf37b41e9631ed0b9acc6cb915ae6d81a29e71f4c
source_summary_hash: 7bc8d7cd11625f7e0c96b5fa03b15805b4c441caa28855e777880e0bd9194662
generated_at: '2026-11-16T11:46:11+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: To further improve security for our customers, we are changing the
  default session length to 16 hours
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:11+00:00'
  input_hash: 4ce2bbed69e8871e513c5e21073ad04cee7ea4a7fe99f5c26de6f6844ae72265
---

# Shorter Default Session Lengths to Improve Google Cloud Security

The blog introduced a 16-hour default session length for existing Google Cloud customers, including customers previously configured with “Never Expire.” When a session expires, users must sign in again; administrators can set organization-level durations from 1 to 24 hours, choose reauthentication requirements, and exempt specific trusted applications. The control applies to the Google Cloud console, the gcloud command-line tool, and other applications requiring Google Cloud scopes.

## Practical use

This can limit continued access after credentials or devices are compromised and support cloud security and compliance management. Administrators can tailor policies by organization and address compatibility with third-party SAML identity providers and server-to-server applications.

## Evidence and limitations

This was a historical blog update for connections to Google Cloud services, not connections to Google services such as Gmail. A third-party IdP may transparently reauthenticate users while its session remains valid; some applications may not handle reauthentication well and may need separate evaluation or trusted-list exemption.

[Source](https://workspaceupdates.googleblog.com/2023/03/google-cloud-session-length-default-update.html)
