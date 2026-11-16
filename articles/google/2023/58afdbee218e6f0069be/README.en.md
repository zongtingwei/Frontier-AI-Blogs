# Use Monitor Mode to Assess Context-Aware Access Policy Impact

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-10-17

The blog introduces Monitor Mode, which lets administrators review the potential impact of a Context-Aware Access (CAA) policy before deploying it. Monitor Mode does not block end users; instead, it shows over time how the policy would block access, with details available in CAA audit logs, and it supports Google Workspace, other Google apps, and third-party SAML apps.

## Practical use

It helps administrators identify affected users and applications before enforcing access restrictions, reducing the risk of disruption when a security policy goes live.

## Evidence and limitations

Monitor Mode reports potential blocking effects without actually enforcing the block. The blog does not provide accuracy or coverage comparisons between the preview and actual policy results. Availability is limited to the listed Enterprise, Education, and Cloud Identity Premium editions.

[Source](https://workspaceupdates.googleblog.com/2023/10/context-aware-access-monitor-mode.html)
