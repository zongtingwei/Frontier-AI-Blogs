# View Google Classroom activity with new audit logs, view adoption and other metrics with BigQuery activity logs

Source: https://workspaceupdates.googleblog.com/2021/09/google-classroom-activity-audit-logs-and-big-query-activity-logs.html

### What’s changing

We’re making two enhancements for Google Classroom, which will help Google Workspace for Education admins surface information about how Classroom is being used in their organization. Specifically, we’re introducing:

- Classroom audit logs in the Admin console
- Classroom activity logs in BigQuery, and Data Studio dashboards.

See below for more information and availability.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjDknd9nMCAKu_wxjRb9nVtHY9hbiDjzeRDuGLc2bSW7SrGI7aBn2ZfwEA4aKQWjSzSMr4S-_fdPtL8oNy6lqNRZGzK5Mtun9JqURM7RBSGjsCUa7By27-4189_0px3ZPPQ1qurnHcnDIM/w640-h462/unnamed.png)

### Who’s impacted

Admins

### Why it’s important

By surfacing Classroom audit logs, Admins can quickly pinpoint who did what in their domain, such as: who removed a student from a class, who archived a class on a certain date, and more.

For Education Standard and Plus customers, admins can [export the Classroom audit log data from the Admin console to BigQuery](https://support.google.com/a/answer/9079365), which allows them to query the data as needed. As a starting point, we’ve provided a [Data Studio report template](https://datastudio.google.com/c/u/0/reporting/4e2e3a69-11a9-460d-8230-e23462e247bb/page/p_3it7ak2zlc/preview), which surfaces your data in an easily digestible format. Admins can copy this template and further customize it using Data Studio.

We hope this makes it easier for admins to quickly look up common activities in their organization and quickly act on scenarios where support may be needed.

### Getting started

- **Admins:** Visit the Admin Console to access [Classroom audit logs](https://admin.google.com/ac/reporting/audit/classroom). Visit the Help Center to learn more about [Classroom audit logs](https://support.google.com/edu/classroom?p=audit_logs) and how to [access Classroom activity logs in the BigQuery Data Studio](https://support.google.com/edu/classroom?p=bigquery_logs).
- **End users:** There is no end user impact or action required.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature starting on September 9, 2021

### Availability

**Classroom audit logs**

- Available to Google Workspace Education Fundamentals, Education Plus, Teaching and Learning Upgrade, Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, and Enterprise Plus Frontline, and Nonprofits, as well as G Suite Basic and Business customers

**BigQuery Logs + Data Studio Templates**

- Available to Google Workspace Education Standard and Education Plus customers
- Not available to Google Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, Enterprise Plus, Frontline, Education Fundamentals, the Teaching and Learning Upgrade, and Nonprofits, as well as G Suite Basic and Business customers
