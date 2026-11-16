---
article_id: 04a9f599a80fbf8f1566
source_content_hash: a1b93609b6871b70597d71554a69c4e3d666e43aa05a107696599827c84d51a2
source_summary_hash: 2072717c893f9252da9f2fd44ac71c8c969cb82cbd056834a9321d91288d262e
generated_at: '2026-11-16T11:27:44+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We built Password Checkup so that no one, including Google, can learn
  your account details.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:46+00:00'
  input_hash: 9aea71f777cfcdb3625e117f8107a26cca3f0dd708d47d69a6ee0549f0e248a8
---

# Google introduces breached-password checking and cross-account security event sharing

The blog introduced the Password Checkup Chrome extension, which checked login credentials against more than 4 billion known compromised credentials and prompted password changes on a match, using privacy-preserving techniques developed with cryptography researchers at Google and Stanford. It also introduced Cross Account Protection, which shared limited security event information with participating apps where users had signed in with Google to help address risks such as account hijacking; Firebase and Google Cloud Identity for Customers & Partners included the feature by default at the time.

## Practical use

The article explains two mechanisms—compromised credential alerts and cross-service security event notifications—and provides a reference for privacy-preserving detection, minimal event sharing, and third-party integration requirements.

## Evidence and limitations

The extension was its first version at the time, and its detection scope depended on known compromised credentials; cross-account protection required app integration. The article does not detail the cryptographic implementation or provide independent evaluation. Its claim of a tenfold risk reduction concerns an existing Google Account password-reset measure, not the new extension.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/google-password-checkup-cross-account-protection)
