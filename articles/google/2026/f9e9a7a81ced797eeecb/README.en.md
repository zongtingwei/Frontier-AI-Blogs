# Google Meet Audit Logs Add Join Permission Types and Authorizing Users

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-02

The blog introduced join permission types in Google Meet endpoint audit events. For users who requested to join, logs would also identify the participant who admitted them; for meeting room hardware joining a client-side encrypted meeting through delegated authentication, logs would identify the user who signed in to grant access. The announcement covered all Google Workspace customers, with full rollout scheduled to start on March 2, 2026, for Rapid and Scheduled Release domains and feature visibility expected within one to three days.

## Practical use

Administrators can use these records to trace admission authorization for participants and meeting room devices, supporting meeting access audits and investigations.

## Evidence and limitations

Additional information about authorizing users applies only to the endpoint scenarios specified in the post. The announcement provides no validation of log completeness, security outcomes, or actual deployment results.

[Source](https://workspaceupdates.googleblog.com/2026/02/improved-join-permission-logging-for-Meet-audit-events.html)
