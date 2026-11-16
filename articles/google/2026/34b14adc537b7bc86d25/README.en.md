# Managed third-party apps gain corporate data transfers with personal account isolation

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-03

The blog described revised transfer restrictions for corporate Workspace accounts: data could move to authorized, managed third-party apps, while transfers to personal accounts within the same managed Google app or to unmanaged personal apps were blocked. In its example, a client's email address from corporate Gmail could be pasted into a managed CRM but not into personal Gmail. The feature was off by default; administrators could enable it by organizational unit and enforce restrictions for each Workspace app using iOS AppConfig through their MDM provider.

## Practical use

The announcement can guide administrators in configuring data transfers between corporate email and managed apps such as a CRM while maintaining boundaries between corporate data and personal accounts.

## Evidence and limitations

The text described an iOS AppConfig management scenario with no end-user setting. Eligible editions at the time were Enterprise Standard/Plus, Education Standard/Plus, Frontline Standard, Enterprise Essentials Plus, and Cloud Identity Premium. The example illustrated intended behavior rather than independent security validation.

[Source](https://workspaceupdates.googleblog.com/2026/06/enhanced-data-protection-for-managed-third-party-apps.html)
