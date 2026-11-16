# Unified experience for Gmail logs in BigQuery, configure your existing Gmail logs to route to Workspace logs

Source: https://workspaceupdates.googleblog.com/2022/08/unified-experience-for-workspace-logs-in-bigquery.html

### What’s changing

In the coming months, we will move the location of the existing [Gmail logs in BigQuery](https://support.google.com/a/topic/7233311) to [Google Workspace logs and reports in BigQuery](https://support.google.com/a/topic/9079469). This change will only impact existing Google Workspace customers, who have BigQuery Export enabled. New customers will be guided through setting up a Workspace BigQuery project for Gmail logs.

While this change is happening, for a brief period of time, Gmail data will be exported to both the Gmail logs and the Workspace logs — existing Google Workspace customers who are impacted will receive an email notification with more information in the coming weeks.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjgutjOggUwjXMZVIPSJtk7uq-nMFRmb5y5GMJ99pfS7dbDgUi-SwQvqkJBMZ1PUZYrx75glMQVf8ZG3gSDqyFJtZiqafDrvNWA1oZrNL00Pq3ZXIR7Ia_UhqPGvKx8aI4q7yEaxPIM0lSPiQaG999KIrrbsEtvqavsGC9qjP-5o3bjp0p5CgowvGJB/s16000/2.png)

*Gmail logs in BigQuery*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhm6kRz8S5wZo8FUtcaX1LD7rqNSgGeW9DVmjXVLVw5vhRhkr6Z4z0jgsj7Wxz5PYBsw8seu3KcyT07m1vIrohuzU1GFEzEq7O8TBkcphIJQsoFFnUmgTLdjYUYUAGlnptBm8ZaJL-vggJNqidIlfvsTjKBEFTskyy-GqSB6M-9Slr6wqFCGZRqBWop/s16000/1.png)

*Migrating to Unified Workspace logs in BigQuery*



### Who’s impacted

Admins

### Why it’s important

This change will create a single space to access all of your Google Workspace audit events and eliminate the need to switch between various sources of truth.

Once this merger is completed, you will not be able to use [Gmail logs in BigQuery](https://support.google.com/a/topic/7233311) in the Admin console. Visit the Help Center for [more information](https://support.google.com/a/answer/12367585), including detailed step-by-step instructions on handling this change.

### Additional details

**Temporary dual export period and BigQuery storage requirements**

Once Gmail logs are set to be exported to Workspace Logs, this data will temporarily exported to two destinations:

- Your previous, Gmail-only BigQuery project
- Your new or existing Workspace BigQuery project, which stores data for all Google Workspace applications

This will also impact your BigQuery quotas limits and how often they have to refresh, as well as the [cost associated with exporting logs to BigQuery](https://cloud.google.com/bigquery/pricing#data_ingestion_pricing). To avoid impact on your quotas and duplicative data, we strongly recommend [turning off Gmail log exports to your Gmail-only BigQuery projects](http://support.google.com/a/answer/12367585#step4).

### Getting started

- **Admins:** Visit the Help Center to learn more about [Google Workspace logs and reports in BigQuery](https://support.google.com/a/topic/9079469?hl=en&ref_topic=4490889) and [moving your views, queries, and scripts from Gmail logs in BigQuery to Workspace logs in BigQuery](https://support.google.com/a/topic/9079469?hl=en&ref_topic=4490889).
- **End users:** There is no end user impact.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on August 10, 2022

### Availability

- Available to Google Workspace Enterprise Essentials, Enterprise Standard, Enterprise Plus, Education Plus, Education Standard
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Frontline, and Nonprofits, as well as legacy G Suite Basic and Business customers
