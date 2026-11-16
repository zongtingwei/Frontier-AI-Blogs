# Reminder: Absolute Metrics Removed from the Admin Console Reports API

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-05-24

The blog reminds readers that starting May 29, 2018, absolute count metrics for Google Drive would be removed from the Admin console Reports API and replaced by activity-based metrics. The change had been announced earlier, and the Admin console interface had been updated in October 2017. The old metrics would no longer be available through the Reports API after that date.

## Practical use

Scripts and data pipelines using the Drive reporting API needed to move to activity-based metrics and review reports or alerts that depended on absolute counts.

## Evidence and limitations

The source gives the removal date and metric category but no specific field names, replacement mapping, or migration code; it is a 2018 change reminder.

[Source](https://workspaceupdates.googleblog.com/2018/05/reminder-absolute-metrics-removed-from.html)
