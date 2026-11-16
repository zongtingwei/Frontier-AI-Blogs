# Google Chat app dropdowns support dynamic external data sources

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-06

The blog introduced dynamic external data sources for Google Chat app dropdowns, allowing queries and filtering as users typed for workflows with thousands of options, such as ticket assignment or file selection from large databases. The update supported fuzzy search and search-as-you-type for static and remote sources across the web, Android, and iOS; developers could also set a minimum character count to trigger queries, while Google stated that dynamic loading avoided latency associated with large static lists.

## Practical use

Guides developers designing selection controls with many candidates, using input thresholds to control query triggering and reducing manual navigation through long lists.

## Evidence and limitations

The announcement stated that the feature was available at the time to all Workspace customers and Workspace Individual subscribers. Developer implementation was required, with no administrator or end-user setting. Performance improvements were official descriptions without latency measurements or load-test results.

[Source](https://workspaceupdates.googleblog.com/2026/03/new-dynamic-data-source-support-for-dropdowns-in-Google-Chat-apps.html)
