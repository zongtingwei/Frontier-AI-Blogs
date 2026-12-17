# Google Workspace Beta Automatically Applies Client-Side Encryption by Policy

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-05

The blog introduced a Policy-Based Enforcement beta that let administrators automatically apply client-side encryption to sensitive files matching rules in the Workspace Rules Engine, replacing manual encrypted copies and deletion of unencrypted originals. Encryption occurred in place and preserved the original URL, covering supported Google, Microsoft Office, PDF, image, and other files in My Drive and shared drives. Users received notifications, while administrators could audit outcomes in SIT and receive KACLS issue alerts.

## Practical use

Security teams could integrate encryption into existing data-governance rules, protect sensitive files centrally, and monitor enforcement outcomes as a control for rigorous compliance requirements.

## Evidence and limitations

Access required beta allowlist enrollment and Assured Controls or Assured Controls Plus with Enterprise Plus. The feature was off by default and required application and configuration. Supporting ITAR, EAR, or HIPAA requirements does not guarantee compliance.

[Source](https://workspaceupdates.googleblog.com/2026/11/automatically-apply-client-side-encryption-to-confidential-Editors-and-Drive-files-now-available-in-Beta.html)
