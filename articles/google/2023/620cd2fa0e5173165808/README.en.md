# Google Sheets Adds 11 Functions for Advanced Analysis

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-02-01

The blog announced 11 Sheets functions covering timestamp conversion, sampling-margin calculation, array reshaping and selection, horizontal or vertical stacking, and naming intermediate results with LET. The rollout was paused for performance and quality evaluation, then resumed on March 1; Google stated that all Rapid Release and Scheduled Release domains would have access by March 14, 2023.

## Practical use

These functions can convert Unix timestamps to UTC datetimes, calculate random sampling error for a confidence level, reshape arrays, and make complex formulas shorter and easier to read.

## Evidence and limitations

The announcement records a rollout pause and warns that visibility could take longer than 15 days; there is no administrator control. MARGINOFERROR calculates random sampling error for a supplied range and confidence level, not a guarantee of causal effects or the true error of a population.

[Source](https://workspaceupdates.googleblog.com/2023/01/google-sheets-powerful-functions-advanced-analysis.html)
