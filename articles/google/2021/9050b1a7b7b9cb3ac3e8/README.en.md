# VirusTotal Integration with the Security Investigation Tool

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-10-28

The blog announces that administrators can view VirusTotal reports for Gmail events in the Security Investigation tool, adding file identification, threat reputation, and threat-spread timing; Enhanced reports also include multi-angle detection, related IOCs, interactive threat graphs, and metadata. VirusTotal receives attachment hashes only after an administrator chooses to view a report, and that data is shared with the broader security community.

## Practical use

It can support investigations of suspicious attachments, account inconsistencies, and potential malware by adding context for threat relationships and response prioritization.

## Evidence and limitations

VirusTotal serves as an investigation layer here and does not perform detection or alerting. Report content depends on edition, privilege, and paid subscription; availability is limited to certain Enterprise and Education editions. Examples do not establish device infection or maliciousness.

[Source](https://workspaceupdates.googleblog.com/2021/10/virustotal-security-investigation-tool-integration.html)
