# Consolidated Google Groups audit logs now available in G Suite and GCP

Source: https://workspaceupdates.googleblog.com/2019/05/google-groups-audit-logs-adminsdk-gcp-api.html

### What’s changing

Consolidated Google Groups audit logs are now available in the
[G Suite AdminSDK Reports API](https://developers.google.com/admin-sdk/reports/v1/appendix/activity/groups-enterprise)and

[GCP Cloud Audit Logs](https://cloud.google.com/logging/docs/audit/). Specifically you’ll notice:

- **Changes in the G Suite AdminSDK Reports API:** We’re introducing a new consolidated log named groups\_enterprise, which includes changes to groups and group memberships across all products and APIs. These were previously split across the groups and admin audit logs.
- **Changes in GCP Cloud Audit Logging:** We’re adding Google Groups information to Cloud Audit Logs (CAL) in Stackdriver. See our Cloud Blog post for more details on [how this could help GCP customers](https://cloud.google.com/blog/products/identity-security/cloud-audit-logs-integrated-audit-transparency-for-gcp-and-g-suite). Note that this will not change visibility of these logs in the G Suite Admin console - it just adds them to Cloud Audit Logs (CAL) in Stackdriver as well.

### Who’s impacted

G Suite and GCP Admins only
### Why you’d use it

These changes will help improve the security and usability of Groups as an IAM tool by streamlining administration, transparency, and access monitoring.
### How to get started

- **Admins:**
- **Changes in the G Suite AdminSDK Reports API:** Get started with the [AdminSDK Reports API](https://developers.google.com/admin-sdk/reports/v1/get-start/getting-started).
- **Changes in GCP Cloud Audit Logging:** This is an opt-in feature that can be enabled at *G Suite Admin console > Company profile > Legal & Compliance > Sharing options.* 
- **End users:** No action needed.

### Additional details

**Changes in the G Suite AdminSDK Reports API**

Changes to groups have historically been logged in either the

[groups](https://developers.google.com/admin-sdk/reports/v1/appendix/activity/groups)or

[admin](https://developers.google.com/admin-sdk/reports/v1/reference/activity-ref-appendix-a/admin-event-names)audit logs. Changes made in the

[Google Groups](https://groups.google.com/)product are logged in the groups log while changes made through admin tools like the Admin console, AdminSDK, and GCDS are logged in the admin log. As part of our efforts to streamline administration and increase transparency, we’re introducing a new consolidated log named

[groups\_enterprise](https://developers.google.com/admin-sdk/reports/v1/appendix/activity/groups-enterprise), which includes changes to groups and group memberships across all products and APIs. This new log is now available through the AdminSDK Reports API and will be available in the Admin console in the future.

**Changes in GCP Cloud Audit Logging**

Google Groups are the recommended way to grant access to GCP resources when using IAM policies. GCP customers have told us that having group audit logs available in Google Cloud Audit Logs would help streamline security and access monitoring. With that in mind, we’re adding Google Groups information to Cloud Audit Logs (CAL) in Stackdriver. See our Cloud Blog post for more details on

[how this can help GCP customers](https://cloud.google.com/blog/products/identity-security/cloud-audit-logs-integrated-audit-transparency-for-gcp-and-g-suite).

### Helpful links

[Cloud Blog: Integrated Google Groups Audit Transparency from G Suite to GCP Cloud Audit Logs](https://cloud.google.com/blog/products/identity-security/cloud-audit-logs-integrated-audit-transparency-for-gcp-and-g-suite)

[Get started with the G Suite AdminSDK Reports API](https://developers.google.com/admin-sdk/reports/v1/get-start/getting-started)

### Availability

**Rollout details**

- [Rapid Release domains](https://support.google.com/a/answer/172177): Full rollout (1-3 days for feature visibility) starting on May 1, 2019
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1-3 days for feature visibility) starting on May 1, 2019

**G Suite editions**

- Google Groups are available to all G Suite editions.

**On/off by default?**

- G Suite AdminSDK Reporting API for consolidate group events will be ON by default.
- GCP Cloud Audit Logging for groups will be OFF by default and can be enabled at the domain level.


**Stay up to date with G Suite launches**
