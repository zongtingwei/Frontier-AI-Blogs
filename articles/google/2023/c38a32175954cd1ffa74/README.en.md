# Sensitive Content Snippets for DLP Violations

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-12-06

Admins can enable Sensitive Content Snippets for DLP events in Drive, Chat, and Chrome. The security investigation tool records limited context about the matched content that triggered a violation, including the detector ID, starting character, and matched length, helping administrators assess actual risks, identify false positives, and choose a response. The feature is off by default.

## Practical use

Security investigators can review limited trigger context alongside a DLP alert to distinguish genuine leakage risks from false positives and decide on follow-up action.

## Evidence and limitations

Admins reviewing snippets need the “view sensitive content” privilege, and only super administrators can hide or unhide sensitive data. The feature is disabled by default and limited to the listed Workspace, Cloud Identity Premium, and BeyondCorp Enterprise customers.

[Source](https://workspaceupdates.googleblog.com/2023/12/data-loss-prevention-rule-violation-snippets.html)
