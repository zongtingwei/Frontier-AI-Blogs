# Stronger Identity Verification for Sensitive Gmail Actions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-08-23

The blog describes additional protection for creating, editing, or importing filters, adding forwarding addresses, and enabling IMAP in Gmail. Google evaluates the session performing the action and presents a “Verify it’s you” challenge when it appears risky. A second trusted factor can confirm the action; a failed or incomplete challenge triggers a “Critical security alert” on trusted devices.

## Practical use

Useful for reducing unauthorized changes to mailbox rules, forwarding, and IMAP settings, and for understanding when security challenges may appear.

## Evidence and limitations

The feature supports actions within Google products for users who use Google as their identity provider; SAML users were not supported at the time. The post records a rollout pause on September 8, 2023 and resumption on September 28, but does not explain the risk-scoring rules.

[Source](https://workspaceupdates.googleblog.com/2023/08/stronger-protections-for-sensitive-gmail-actions.html)
