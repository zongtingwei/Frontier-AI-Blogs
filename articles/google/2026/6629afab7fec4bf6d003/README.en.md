# Google Meet Now Uses Post-Quantum Cryptography

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-12

The blog announces that Google Meet calls now use post-quantum cryptography (PQC), starting with laptop web clients and meeting room hardware, with mobile support coming soon. The change guards against potential future cryptographically relevant quantum computers, particularly the Store Now, Decrypt Later risk of traffic being harvested and decrypted later; the blog notes no such quantum computer exists today. Meet previously used quantum-safe encryption for client-side encrypted (CSE) calls, the update is invisible to users, and no admin or end-user action is required; the gradual rollout for web and room hardware started October 12.

## Practical use

Security and compliance teams can track the scope, timeline, and zero-configuration nature of Meet's encryption upgrade when assessing quantum-safe migration of their communication infrastructure, and the blog links Google Cloud's PQC roadmap as a reference.

## Evidence and limitations

Mobile support was not yet available at publication; the threat is theoretical since no cryptographically relevant quantum computer exists, and the protection addresses possible future decryption of collected traffic.

[Source](https://workspaceupdates.googleblog.com/2026/10/google-meet-now-uses-post-quantum-cryptography.html)
