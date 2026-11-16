# Google Password Manager expands cross-device passkey storage and synchronization

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-19

The blog introduced passkey storage in Google Password Manager on Windows, macOS and Linux in addition to Android, with ChromeOS in Beta testing at the time; saved passkeys could synchronize automatically across devices. Previously, using saved passkeys on other devices required scanning a QR code with Android, while the new approach introduced a Google Password Manager PIN, allowing access on a new device with that PIN or an Android screen lock. Google stated that the mechanism provided end-to-end encryption preventing even Google from accessing the passkeys; the PIN defaulted to six digits, with an option for a longer alphanumeric PIN.

## Practical use

Explains the workflow for cross-device passkey synchronization and the roles of the Google Password Manager PIN and Android screen lock when accessing passkeys on a new device.

## Evidence and limitations

Platform support reflects the announcement at the time, with ChromeOS only in Beta testing. The article did not provide encryption implementation details or an independent security audit, and does not establish compatibility with every device and website.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/google-password-manager-passkeys-update-september-2024)
