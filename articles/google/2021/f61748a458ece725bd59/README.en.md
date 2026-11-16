# Alert Center Enrichment with VirusTotal Threat Context

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-07-26

The blog described direct VirusTotal report enrichment in Google Workspace Alert Center: when an alert contains a supported domain, file hash, or IP address, administrators can view a Standard report, while paid VirusTotal users can automatically receive an Enhanced report. The integration supports investigation and remediation rather than detection or alerting; Google shares relevant information with VirusTotal only when an administrator requests a report for a specific entity.

## Practical use

Useful for adding reputation, timing, related indicators of compromise, and threat-graph context while investigating Workspace security alerts.

## Evidence and limitations

VirusTotal is an investigation layer over alerts, not a detection engine. Enhanced features depend on paid subscription and login status, and availability was limited to the Workspace editions listed in the post. Further research on the VirusTotal website counts toward standard quota.

[Source](https://workspaceupdates.googleblog.com/2021/07/virustotal-alert-center-integration-generally-available.html)
