# Google Meet hardware gains private certificate authority trust configuration

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-01-16

The blog introduced support for Google Meet hardware to trust HTTPS certificates signed by private certificate authorities, allowing touch controllers to load third-party room-control user interfaces, including systems such as Q-SYS. Previously, these interfaces required certificates signed by public CAs; Google stated that the new approach could reduce associated signing costs and management complexity. Gradual rollout was scheduled to begin on January 23, 2025, with up to 15 days for visibility; administrators handled configuration, with no action required from end users.

## Practical use

The feature offered administrators deploying third-party room-control interfaces a private-CA certificate option, helping bring the associated HTTPS trust configuration under organizational management.

## Evidence and limitations

At the time, availability covered all Workspace customers with Google Meet hardware, but Android devices were not yet supported. Reduced costs and complexity are qualitative claims from Google; the source provides no quantitative comparison or security-testing results.

[Source](https://workspaceupdates.googleblog.com/2025/01/private-certificate-authorities-for-google-meet-hardware-devices.html)
