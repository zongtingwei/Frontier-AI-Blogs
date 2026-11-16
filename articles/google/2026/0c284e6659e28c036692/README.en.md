# Google Sheets adds the SHEET and SHEETS functions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-23

The blog introduced two Google Sheets functions for calculations involving multiple sheets: SHEET(value) returned the sheet number associated with a specified name or reference, or the number of the sheet containing the formula when no argument was supplied; SHEETS() returned the total number of sheets in the spreadsheet. Both recalculated when a sheet was added, deleted, moved, or renamed. A gradual rollout to all Workspace customers and personal accounts was scheduled to start February 23, 2026, with up to 15 days for feature visibility.

## Practical use

Enables formulas to obtain sheet positions and total sheet counts in multi-tab spreadsheets, supporting calculations that update as document structure changes.

## Evidence and limitations

SHEETS() accepts no arguments, including sheet ranges; supplying an argument produces an error. The post provided no complex formula examples or performance evaluation.

[Source](https://workspaceupdates.googleblog.com/2026/02/two-new-functions-in-google-sheets.html)
