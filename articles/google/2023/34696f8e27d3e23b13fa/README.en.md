# Gmail Client-Side Encryption Improves Recipient and Attachment Checks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-06-30

Gmail client-side encryption added two indicators: recipients who cannot receive encrypted messages appear as red chips and must be removed before sending, while encrypted messages are checked for blocked attachment types. If a blocked type is found, Gmail shows a warning banner and prevents the file from being downloaded.

## Practical use

When composing an encrypted email, users can detect incompatible recipients earlier and avoid failed delivery. Recipients can identify attachment types blocked by Gmail before downloading, while administrators can use the behavior to guide organizational setup and user procedures.

## Evidence and limitations

The feature requires client-side encryption to be enabled by an administrator and was limited to Enterprise Plus, Education Plus, and Education Standard. The blog describes Gmail’s file-type blocking and compatibility prompts; it does not claim to provide a complete judgment of an attachment’s safety or maliciousness. Gradual rollout began June 30, 2023.

[Source](https://workspaceupdates.googleblog.com/2023/06/improvements-for-client-side-encryption.html)
