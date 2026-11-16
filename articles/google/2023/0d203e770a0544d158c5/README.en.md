# Google Sheets Adds Localized Formatting and Automatic Semicolon Detection

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-02-07

The blog announced two Sheets improvements. The decimal key on a numeric keypad now inserts the region-specific decimal separator determined by the spreadsheet locale, such as a comma in France. During CSV import, Sheets also autodetects semicolons as column separators, removing the need to enter a custom delimiter when commas are used for decimals.

## Practical use

Useful for cross-region collaboration and localized CSV processing, reducing manual delimiter changes and column-splitting errors.

## Evidence and limitations

The decimal separator depends on the spreadsheet locale. The announcement does not describe behavior for every legacy file or complex CSV edge case, and there is no administrator control.

[Source](https://workspaceupdates.googleblog.com/2023/02/expanding-power-of-google-sheets.html)
