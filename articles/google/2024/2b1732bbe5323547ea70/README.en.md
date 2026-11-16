# Trusted Types Extended to Gmail to Defend Against DOM XSS

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-01-12

Google extended Trusted Types to Gmail to reduce the risk of DOM cross-site scripting by limiting string-based use of DOM APIs. The new enforcement mode requires third-party extensions to use typed objects when assigning values to DOM APIs; developers can remove offending code, use safevalues or DOMPurify, or create a Trusted Types policy.

## Practical use

Useful for developers maintaining Chrome extensions that modify Gmail’s DOM, so they can update code before enforcement causes breakage.

## Evidence and limitations

There is no administrator control or end-user setting, and the feature does not eliminate all web security risks. Third-party extensions that are not made compliant may have their DOM manipulations blocked by the browser.

[Source](https://workspaceupdates.googleblog.com/2024/01/extending-trusted-types-to-gmail.html)
