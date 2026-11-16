# Gmail lets users manage hardware key certificates for client-side encryption

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-30

The blog introduced hardware key certificate management in Gmail, allowing users with hardware keys such as PIV/CAC smartcards to manage digital signature and encryption certificates directly in settings rather than having administrators upload encryption keys for them. Administrators must first enable and install the Workspace Hardware Keys application on users’ devices; the official explanation states that client-side encryption makes email bodies and attachments indecipherable to Google servers, with customers controlling the keys and the identity service used to access them.

## Practical use

Useful for adjusting hardware key deployment and certificate configuration workflows so users can maintain their own certificates after device preparation, reducing administrator handling.

## Evidence and limitations

At the time, availability was limited to Google Workspace Enterprise Plus customers with Assured Controls and Assured Controls Plus. User configuration still depended on prior application deployment by administrators, and the article provided no independent security testing results.

[Source](https://workspaceupdates.googleblog.com/2025/06/hardware-key-certificate-management-for-client-side-encryption-in-gmail.html)
