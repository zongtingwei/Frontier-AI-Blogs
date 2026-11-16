# Gemini names Google Sheets tables automatically to support dynamic references

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-27

The blog explained that after users accepted a “Convert to table” suggestion in Google Sheets, Gemini would automatically format the data as a table and generate a meaningful name, such as Project_Status. Table references could replace cell coordinates with table and column names and appear in formula autocomplete suggestions; adding or removing table rows automatically expanded or contracted formula reference ranges, reducing manual range maintenance.

## Practical use

This could help maintain project status or expense tables with frequently changing records, making summary formulas easier to read and reducing reference-range adjustments.

## Evidence and limitations

Users needed smart features and personalization enabled and an eligible subscription listed in the post; table suggestions were enabled by default and could be disabled in the Tools menu. Dynamic range updates do not guarantee correct formula logic or input data, and the post provided no evaluation of naming quality or calculation accuracy.

[Source](https://workspaceupdates.googleblog.com/2025/08/gemini-in-google-sheets-helps-you.html)
