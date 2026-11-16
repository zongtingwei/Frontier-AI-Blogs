# DBSC Reaches General Availability in Chrome on Windows to Reduce Stolen Session Cookie Risks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-28

The blog announced that Device Bound Session Credentials (DBSC) in Chrome on Windows moved from beta to general availability, strengthening post-login security by binding session cookies to the device used for authentication and reducing the risk of stolen cookie exploitation. It was enabled by default for Workspace, with no administrator option to disable it or end-user setting; administrators could combine it with context-aware access and inspect binding event logs in the security investigation tool. The announcement stated that gradual rollout began on May 25, 2026, with visibility taking up to 60 days.

## Practical use

Security administrators could use the announcement to understand changes to post-login session protection, monitor DBSC binding events through audit logs, and assess integration with context-aware access.

## Evidence and limitations

The announcement concerned Chrome on Windows and listed availability for all Workspace customers, Workspace Individual subscribers, and personal Google account users. It claimed reduced session theft risk without quantitative testing and did not guarantee prevention of all malware attacks or account takeovers.

[Source](https://workspaceupdates.googleblog.com/2026/05/prevent-account-takeovers-with-DBSC-now-generally-available-in-the-Chrome-browser-for-Windows.html)
