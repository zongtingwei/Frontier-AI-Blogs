---
article_id: 254c5918a8f3b2548e06
source_content_hash: 400c2a3af1ef0aed8fb24874de93b5f172649b6a11d07bc753078496526dfc45
source_summary_hash: 21dd223a32d256697f3343190306b5b034d407b37375d447c07536c72a7ad7fe
generated_at: '2026-11-16T12:53:05+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: making Google prompt the first choice when users turn on 2SV
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:05+00:00'
  input_hash: aa721a79eab8f37d3c943bca5653e12e2e396e8e514f82f11eb343fd6a192934
---

# Make Google Prompt the Primary Choice for 2-Step Verification

The blog announces that Google Prompt becomes the first option when users enable 2-Step Verification, replacing SMS as the default choice; users can still set up SMS, Google Authenticator, or backup codes as alternatives. The change affects only users who have not yet configured 2-Step Verification, while existing settings remain unchanged; users without a compatible phone are prompted to use SMS.

## Practical use

Useful for guiding new users toward phone-prompt authentication while retaining SMS, an authenticator app, or backup codes as alternatives.

## Evidence and limitations

Google Prompt requires a data connection; iOS users must install the Google app; accounts using Security Keys could not use Google Prompt at that time. The blog says rollout covered all G Suite editions gradually, and existing 2-Step Verification settings were unaffected.

[Source](https://workspaceupdates.googleblog.com/2017/10/making-google-prompt-primary-choice-for-2sv.html)
