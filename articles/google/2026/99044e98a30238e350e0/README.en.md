# Google Sheets updates error reporting, parameter support, and calculation logic for selected functions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-07

The blog described updates to selected Google Sheets functions: HYPERLINK, VALUE, T.TEST, and others would more accurately surface underlying errors such as broken URLs and zero-variance denominators, avoiding concealed data issues. HYPGEOM.DIST, NORM.S.DIST, LOGNORM.DIST, and other functions gained parameter support to improve compatibility with imported spreadsheets, while CUMIPMT, FREQUENCY, and others received calculation logic changes intended to make results more precise and predictable.

## Practical use

Helps spreadsheet maintainers identify function categories to prioritize when troubleshooting complex spreadsheets, importing external files, and checking formula results.

## Evidence and limitations

Only selected functions were affected. The post did not enumerate the new parameters or calculation rules or provide quantitative validation. At the time, the updates were offered to Workspace customers and personal accounts, with no administrator or user setting.

[Source](https://workspaceupdates.googleblog.com/2026/03/greater-control-and-error-visibility-for-Google-Sheets-formulas.html)
