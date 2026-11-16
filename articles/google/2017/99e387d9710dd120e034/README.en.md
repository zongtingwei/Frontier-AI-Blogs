# Admin Reports Now Show the Latest Available Data

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-04-18

The Admin console changed Highlights, Aggregate Reports, and Security reports to show the latest available metric for each data source by default and removed the date picker; delayed metrics are identified with “latest data available” text, and some stale values may carry an asterisk. The Reporting API was unaffected, and administrators could still query historical date ranges through the API; the report controls for the last 7 days, last month, and last 6 months continued to work.

## Practical use

The change helped administrators distinguish currently available data from delayed metrics and reduced confusion between a report date and data freshness while preserving historical queries through the Reporting API.

## Evidence and limitations

“Latest” meant the latest data available from each source and could still be delayed; the post noted that Docs reporting data could be delayed by three or more business days. The change affected the Admin console display only, not the Reporting API.

[Source](https://workspaceupdates.googleblog.com/2017/04/updates-to-admin-console-to-always-show-latest-date-date-picker-removal.html)
