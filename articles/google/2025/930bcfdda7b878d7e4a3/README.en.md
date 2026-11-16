# Google Meet introduces Silent Test for large-scale eCDN configuration validation

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-16

The blog introduced Silent Test mode: viewers play media served by Google's servers while clients build a peer network, exchange actual media, and generate network load to simulate eCDN delivery. Administrators can validate peering policies and network configurations using real users and devices, with labeled test statistics and connectivity issues available in Meet Quality Tool; the official claim of up to 95% bandwidth savings describes eCDN capability, not a test result for this mode.

## Practical use

Useful for checking peer connectivity and bandwidth issues across large or geographically distributed networks, providing real network data to inform eCDN policy adjustments.

## Evidence and limitations

The mode is off by default and requires initial eCDN setup. Simulation still creates real network load and is not impact-free. The announcement specified a gradual rollout starting December 15, 2025, with up to 15 days for visibility, limited to Enterprise Standard, Enterprise Plus, Enterprise Essentials Plus, and Education Plus.

[Source](https://workspaceupdates.googleblog.com/2025/12/validate-meet-ecdn-configuration-silent-test.html)
