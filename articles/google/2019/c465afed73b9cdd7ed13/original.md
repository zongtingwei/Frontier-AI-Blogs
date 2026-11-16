# Making active user metrics more detailed in the Admin console

Source: https://workspaceupdates.googleblog.com/2019/06/updated-active-user-metrics.html

### What’s changing

We’re making changes to how we calculate active users across G Suite applications in your organization. Specifically, you’ll see more accurate metrics on active users for the following applications:
- Gmail
- Calendar
- Hangouts Chat
- Hangouts Meet

### Who’s impacted

Admins only
### Why this matters

Previously, we pulled app activity data from multiple sources, which sometimes resulted in discrepancies across reporting tools, like Work Insights and the
[Reports section of the Admin console](https://support.google.com/a/answer/4579578). To ensure these metrics are consistent, we'll now pull data from one centralized, reliable source which is based on direct user interaction logs. This will help you better analyze app usage in your domain and assess your organization's needs.

### How to get started

- **Admins:** To access Apps usage activity in the Admin console click **Reports**.
- From there, you can see app usage overall, or click into specific apps.
- On the right-hand side, you can filter app usage by: 1 day, 7 days, or 30 days.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhadE7maASU5b61EKw2y7n3oGze7Y4xvm95lGI8jbsfo8EHL8jkj66j43aizXQiN_baULmUa1HqlHmz2Q2bahjqx8UfGCrCC0vLJLZrECul2ZEa6JmcC6oNixp9z7eZzjqDE66ftVcyjcM/s640/image.png)

- **End users:** No action required.

### Additional details

In addition to the Admin console, these updated metrics will also appear in the
[G Suite Admin SDK Reports API](https://developers.google.com/admin-sdk/reports/v1/get-start/getting-started)and BigQuery exports.

### Helpful links

[Developers Guide: Reports API](https://developers.google.com/admin-sdk/reports/v1/get-start/getting-started)

### Availability

**Rollout details**

- [Rapid Release domains](https://support.google.com/a/answer/172177): Full rollout (1-3 days for feature visibility) starting on June 5, 2019
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1-3 days for feature visibility) starting on June 5, 2019

### G Suite editions

Available to all G Suite editions
### On/off by default?

This feature will be ON by default.

**Stay up to date with G Suite launches**
