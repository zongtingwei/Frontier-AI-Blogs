# See Google Drive Events Involving External Users in Audit Logs

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-03-02

The blog says administrators can now see Drive audit-log events involving both their organization and an external organization or user, including copy, move, and access-control changes. For example, if an external guest copies an organizational document into their own organization, that copy event appears in the organization’s audit logs, adding visibility into potential exfiltration activity.

## Practical use

Useful for security and compliance teams investigating file operations created by external collaboration and possible copying or data-exfiltration behavior.

## Evidence and limitations

The feature requires a Google Workspace environment with Drive audit logs. The article does not specify retention periods, event delays, detection accuracy, or the complete scope of visible events. End users have no new action.

[Source](https://workspaceupdates.googleblog.com/2022/03/see-google-drive-events-involving.html)
