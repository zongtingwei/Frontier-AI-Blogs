# NotebookLM adds administrator-configured Context-Aware Access policies

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-17

The blog announced that administrators could configure Context-Aware Access (CAA) policies for NotebookLM and NotebookLM Plus, adding access controls after the services became Workspace core services with enterprise-grade data protection. Policies could set different access levels based on user identity and request context, including location, device security status, and IP address, enabling granular access under organizational policies without a VPN. The announcement stated that the feature was already available to both Rapid Release and Scheduled Release domains at the time.

## Practical use

Administrators could use the announcement to plan conditional access rules for NotebookLM, such as combining device security status and request location when deciding whether to allow access to organizational resources.

## Evidence and limitations

At the time, CAA was available for Enterprise Standard and Plus, Education Standard and Plus, Enterprise Essentials Plus, Frontline Standard, and Cloud Identity Premium. The source provided no deployment tests, security-effectiveness metrics, or concrete policy examples.

[Source](https://workspaceupdates.googleblog.com/2025/03/context-aware-access-notebooklm-.html)
