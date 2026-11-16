# Gmail Announces End of 3DES Support for Incoming SMTP Connections

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-06

The blog announced that Gmail would stop supporting 3DES for incoming SMTP connections from May 30, 2025, stating that email systems still using the cipher would subsequently be unable to deliver messages to Gmail accounts, to reduce risks associated with outdated encryption. Google instructed administrators to check all sending systems and use supported, more modern TLS ciphers; domains that had recently sent mail to Gmail over 3DES would receive notifications, and users receiving affected messages would also see warnings.

## Practical use

Provides a reference for checking email infrastructure migrations, identifying sending systems still using 3DES, and finding traffic inspection guidance and supported ciphers through the source's Help Center links.

## Evidence and limitations

The announcement applied to all Workspace customers and concerned 3DES support for incoming Gmail SMTP connections. The text did not list replacement ciphers or provide results from actual migration or delivery tests.

[Source](https://workspaceupdates.googleblog.com/2025/05/update-for-gmail-support-for-the-3des-encryption-cipher-for-incoming-smtp-connections.html)
