# Visual Updates and Improvements for the To, Cc, and Bcc Fields in Gmail

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-10-20

The blog announces multiple Gmail improvements to the To, Cc, and Bcc fields: a new right-click menu to view a recipient's full name and email, edit display names, copy addresses, and open information cards; avatar chips for recipients; highlighting of external recipients (previously uncontacted externals also show a warning banner); a checkmark indicator for duplicate recipients; and email format validation preventing incorrectly formatted strings from becoming recipient chips. Different domains within the same organization are no longer marked as external. Chrome extensions depending on the current compose UI need compatibility checks.

## Practical use

Users can manage recipients more accurately, spot external recipients, and avoid format errors; developers maintaining Chrome extensions that depend on the Gmail UI can test integrations on Rapid release test accounts before broader rollout.

## Evidence and limitations

The display-name editing menu is not available to Education Fundamentals, Education Standard, Education Plus, or Teaching and Learning Upgrade customers; validation only checks email format, not address validity.

[Source](https://workspaceupdates.googleblog.com/2021/10/visual-updates-for-composing-email-in-gmail.html)
