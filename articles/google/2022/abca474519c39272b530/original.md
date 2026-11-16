# Export log data in near-real time to BigQuery

Source: https://workspaceupdates.googleblog.com/2022/05/export-near-real-time-log-data-for-bigquery.html

### Quick summary

Currently, you can export Google Workspace logs to Google BigQuery for customized and scalable reporting. Exports take place as a daily sync, returning log data that can be up to three days old. With this launch, exported log data streams will be near-real time (under 10 minutes), ensuring fresh data for your export. This helps you stay on top of security threats and analysis with the most up-to-date activity log data.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEijaVuJU6Orq7ZEBncXTqyCg8zLXT3emaPWHZUSGUuDuLLYhC4DILI6HxePNxS7VWFOYt5Q1Fve5G5MESIOTkiZr55487pgizYXcbx0_pHPY_S-rStun1Nk3z2FMgtyr43Jb4E-s32o670NZfoecyvTkg6CqiH45Qm1emlaPrgMui-vIRiZShRkIbus/s16000/unnamed.png)

*Stream activity log data in near-real time when using BigQuery export*

### Getting started

- **Admins:** This feature works automatically if you have [set up service log exports to BigQuery](https://support.google.com/a/answer/9079365). There is no additional admin control for this feature.
- **End users:** There is no end user impact.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on May 18, 2022

### Availability

- Available to Google Workspace Enterprise Standard, Enterprise Plus, Education Standard, and Education Plus
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Education Fundamentals, Frontline, and Nonprofits, as well as legacy G Suite Basic and Business customers
- Not available to users with personal Google Accounts
