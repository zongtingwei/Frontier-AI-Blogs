# Workspace audit logs expand filtering and event fields

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-19

The blog described four Workspace audit-log enhancements: more granular Gmail and Drive resource filtering in the security investigation tool, including classification labels, plus Gmail actor application information filtering; applicable events sent to SecOps also gained application and network fields. AdminSDK Activities.List added RegionCode and OAuthClientId filtering through networkInfoFilter and applicationInfoFilter, respectively, while events published to AdminSDK and BigQuery gained OwnerDetails to identify resource owner types and identities.

## Practical use

Administrators can narrow investigations by sensitive-content labels, region, or application, and use ownership information to trace resources and refine log queries and analysis workflows.

## Evidence and limitations

Availability was limited to Workspace licenses eligible for audit logs, with classification labels available only in some editions; there was no end-user setting, and both release tracks had a gradual rollout of up to 15 days. The specific new SecOps fields appeared only in an image, so the supplied text does not establish the complete list; SHARED_DRIVE appeared in the Owner Type list without further explanation.

[Source](https://workspaceupdates.googleblog.com/2026/03/workspace-audit-logs-new-functionality.html)
