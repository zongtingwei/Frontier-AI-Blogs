# A more secure sign-in flow on Chrome coming May 7th, 2018

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-04-25

The blog announced that starting May 7, 2018, users signing in to G Suite via SAML in Chrome would, after signing in on the SAML provider's site, be brought to a confirmation screen on accounts.google.com. The screen was intended to prevent attackers from silently signing users into attacker-controlled Google accounts via phishing links, shown once per account per device.

## Practical use

Organizations can understand the security purpose and display frequency of the confirmation screen, and how to disable it for trusted domains using the X-GoogApps-AllowedDomains HTTP header or the AllowedDomainsForApps group policy, supporting change management.

## Evidence and limitations

Users who sign in directly or use G Suite or Cloud Identity as their identity provider were unaffected, and the screen was not shown on Chrome OS devices; rollout was extended, potentially longer than 15 days.

[Source](https://workspaceupdates.googleblog.com/2018/04/more-secure-sign-in-chrome.html)
