---
article_id: 3e94957f6aee7a6b10f7
source_content_hash: 6145c2ff24a958c50715dbbc77b786e0e59d883ac0dadbf84965c0477a4df04d
source_summary_hash: dd3b3ec76daada9eace72098df6fe93fd03db63c72db7ccaa756afacc59c690e
generated_at: '2026-11-16T12:44:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gmail IMAP/POP will follow suit and no longer support SSLv3 and RC4
  connections after June 16, 2016
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:12+00:00'
  input_hash: 6354496c9fd4edfa7c07a32501caf0af5da6d94fb428ead78f26cfeb744f59bf
---

# Gmail Gradually Disabling SSLv3 and RC4 for IMAP/POP Mail Clients After June 16, 2016

The blog describes that, following the SMTP deprecation, Gmail IMAP/POP would gradually stop supporting SSLv3 and RC4 connections after June 16, 2016, with full restriction potentially taking longer than 30 days. Most mail clients already favor modern TLS connections, so the majority of users are unaffected; clients that only support SSLv3 and RC4 need updating to recommended TLS configurations, and users on outdated clients may see connection errors for short periods. Google also planned to deprecate SSLv3 and RC4 across all of Google over time.

## Practical use

Alerts admins relying on IMAP/POP to audit mail client encryption configurations and upgrade to recommended TLS standards to avoid connection disruptions after rollout.

## Evidence and limitations

Content reflects a 2016 official launch on gradual rollout (potentially longer than 30 days); it affects only clients using SSLv3/RC4 to connect via IMAP/POP; admin action is required only for domains using insecure connections.

[Source](https://workspaceupdates.googleblog.com/2016/06/gradually-disabling-support-for-sslv3.html)
