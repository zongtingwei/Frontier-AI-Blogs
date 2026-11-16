# Google introduces breached-password checking and cross-account security event sharing

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-02-05

The blog introduced the Password Checkup Chrome extension, which checked login credentials against more than 4 billion known compromised credentials and prompted password changes on a match, using privacy-preserving techniques developed with cryptography researchers at Google and Stanford. It also introduced Cross Account Protection, which shared limited security event information with participating apps where users had signed in with Google to help address risks such as account hijacking; Firebase and Google Cloud Identity for Customers & Partners included the feature by default at the time.

## Practical use

The article explains two mechanisms—compromised credential alerts and cross-service security event notifications—and provides a reference for privacy-preserving detection, minimal event sharing, and third-party integration requirements.

## Evidence and limitations

The extension was its first version at the time, and its detection scope depended on known compromised credentials; cross-account protection required app integration. The article does not detail the cryptographic implementation or provide independent evaluation. Its claim of a tenfold risk reduction concerns an existing Google Account password-reset measure, not the new extension.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/google-password-checkup-cross-account-protection)
