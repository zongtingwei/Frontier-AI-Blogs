---
article_id: 123309284a45101a751f
source_content_hash: ff4084dae24b557b7866989bcf9c18f9b49b36f0563edc2a6ad960812c5fcd81
source_summary_hash: 4c4cf55ad141f809f1788db0d0cd80e47b315226e5f6978c49fc03291b2a45db
generated_at: '2026-11-16T11:27:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When you start using passkeys on a new device, you'll need to know
  either your Google Password Manager PIN
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:54+00:00'
  input_hash: cb81f3a3960aa87a7a7471fd7016ef9d2f417d8f1859d7866271a91273619d0e
---

# Google Password Manager expands cross-device passkey storage and synchronization

The blog introduced passkey storage in Google Password Manager on Windows, macOS and Linux in addition to Android, with ChromeOS in Beta testing at the time; saved passkeys could synchronize automatically across devices. Previously, using saved passkeys on other devices required scanning a QR code with Android, while the new approach introduced a Google Password Manager PIN, allowing access on a new device with that PIN or an Android screen lock. Google stated that the mechanism provided end-to-end encryption preventing even Google from accessing the passkeys; the PIN defaulted to six digits, with an option for a longer alphanumeric PIN.

## Practical use

Explains the workflow for cross-device passkey synchronization and the roles of the Google Password Manager PIN and Android screen lock when accessing passkeys on a new device.

## Evidence and limitations

Platform support reflects the announcement at the time, with ChromeOS only in Beta testing. The article did not provide encryption implementation details or an independent security audit, and does not establish compatibility with every device and website.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/google-password-manager-passkeys-update-september-2024)
