# Gmail logs expand audit-tool and API access and record Gemini message access

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-25

The blog introduced three Gmail log updates: when Gmail was enabled, logs previously restricted to the Security investigation tool became available in the audit and investigation tool, and the Admin SDK Reports API provided programmatic access. When the Gemini app or Gemini for Workspace accessed messages on a user's behalf, a “message content accessed” event would be triggered with client type “API” and actor application name “Gemini or Gemini for Workspace”. The first two changes were available at publication, while the third would roll out gradually over the following weeks.

## Practical use

Helps administrators incorporate Gmail logs into automated audits and use event fields to trace Gemini access to messages on users' behalf, supporting security incident investigations.

## Evidence and limitations

Availability was restricted to Google Workspace customers with audit-log-eligible licenses, with no end-user setting. The post did not specify log retention, completeness of coverage, or detection effectiveness; an access record alone does not establish a security incident.

[Source](https://workspaceupdates.googleblog.com/2025/09/updates-to-gmail-log-events.html)
