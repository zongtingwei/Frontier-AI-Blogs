# How Password Managers Address Data Breaches and Phishing Risks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-02-07

The blog describes Google Password Manager's layered protections at the time: credential management in Chrome and Android, domain matching to control autofill, and Password Checkup warnings for weak or compromised credentials. Google reported checking more than one billion passwords daily and using Protected Computing to protect password privacy during checks; the article also introduces the alpha release of Android Credential Manager with passkey support and the move toward passwordless authentication.

## Practical use

Useful for understanding the distinct problems addressed by credential storage, domain matching, and breach alerts, and as a functional reference for evaluating password managers and application authentication migration.

## Evidence and limitations

Features and checking volume come from Google's account, without independent attack testing or breach detection accuracy figures. Domain matching concerns the autofill process and is not a guarantee against all phishing or account compromise; the alpha release description reflects its status at the time.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/why-password-managers-are-your-safety-net-during-a-data-breach)
