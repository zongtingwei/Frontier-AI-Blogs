# Google Meet expands live-stream quality metrics to support network tuning

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-26

The blog introduced additional quality metrics in audit events recorded for Meet live-stream viewers, helping administrators understand viewing quality and identify network configuration changes that might improve it. The metrics cover both direct media delivery from Google's servers and peer-assisted delivery when eCDN is used; administrators could access them through the Admin SDK, and the announcement stated that they were already available.

## Practical use

Provides a reference for investigating live-stream viewing quality, comparing the two media delivery paths, and identifying possible network adjustments.

## Evidence and limitations

The source provides no detailed metric definitions, diagnostic thresholds, or measured results from network adjustments. Audit events are recorded for live-stream viewers across all Google Workspace customers, but hosting streams requires an eligible Workspace license.

[Source](https://workspaceupdates.googleblog.com/2025/11/fine-tune-network-meet-live-streaming-metrics.html)
