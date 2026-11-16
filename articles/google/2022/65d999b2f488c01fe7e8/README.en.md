# New Delegated VirusTotal Privilege in the Alert Center

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-11

The blog introduces delegated control over access to VirusTotal reports in the Alert Center. Previously, any administrator with the Alert Center privilege could access all VirusTotal reports; administrators can now control which administrators may view them. After rollout, some administrators may lose access and super administrators may need to re-provision it through Admin Privileges > View VirusTotal Reports.

## Practical use

Useful for limiting sensitive threat-investigation reports to administrators with appropriate responsibilities and managing VirusTotal investigation access through delegated privileges.

## Evidence and limitations

The blog states that VirusTotal provides an investigation layer on top of alerts and is not used directly for detection or alerting, and that Google shares no customer information with VirusTotal. The feature is limited to the Workspace editions listed in the post.

[Source](https://workspaceupdates.googleblog.com/2022/05/delegated-admin-virustotal-privilege.html)
