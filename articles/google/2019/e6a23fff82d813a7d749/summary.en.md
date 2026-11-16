---
article_id: e6a23fff82d813a7d749
source_content_hash: 6f1989fd4cd9b378b1c3e98bc99b453181ffc28c05a704650692bc82a7d3dee6
source_summary_hash: 10ed006555778a63edbedb5a3252c9ccae4fb514ed7e509b18f31ef1ec6f9d83
generated_at: '2026-11-16T12:42:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This option will prevent their users from using SMS and voice codes
  for 2-factor authentication
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:54+00:00'
  input_hash: bde43b1c625f372a265e9d7f12c02bbb814d12634276d4cd65207018e593683b
---

# Disable SMS or Voice Codes for 2-Step Verification for More Secure Accounts

G Suite added an admin option to disable telephony-based 2-Step Verification methods, preventing users in the domain from using SMS and voice codes for two-factor authentication. Admins can apply the policy per OU/group via Admin console > Security > Advanced security settings; the policy is not enabled by default.

## Practical use

Admins can enforce stronger second factors such as security keys, Google Authenticator, or Google Prompt to improve account security. The blog notes admins should consult the Help Center to avoid locking out users whose only 2SV method is SMS/voice.

## Evidence and limitations

Admin-only configuration; not enabled by default. Users with SMS/voice as their only 2SV method will be unable to sign in once the policy is enforced, so a transition plan is needed.

[Source](https://workspaceupdates.googleblog.com/2019/03/more-control-over-2-step-verification-security-phone-sms.html)
