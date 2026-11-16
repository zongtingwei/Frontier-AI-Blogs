# Automatic group membership management with dynamic groups, now generally available

Source: https://workspaceupdates.googleblog.com/2021/02/automatic-membership-management-dynamic-groups-generally-available.html

### Quick launch summary

Dynamic groups are now generally available. Dynamic groups work the same as other Google Groups, but with the added benefit that their memberships are automatically kept up to date with a membership query. Dynamic groups can be based on one or many user attributes, including addresses, locations, organizations, and relations.

By automating membership management you can increase security, reduce errors, and alleviate user frustration while minimizing the burden on admins.

See our beta announcement for [more details and example use cases for dynamic groups](https://workspaceupdates.googleblog.com/2020/09/dynamic-groups-automatic-membership-google.html). Note that at launch, you won’t be able to manage policies—like [context-aware access policies](https://support.google.com/a/answer/9275380)—using dynamic groups. We are working on adding this functionality in the future, and will announce it on the [Workspace Updates blog](https://workspaceupdates.googleblog.com/) when it’s available.

This joins our other recent announcements for features that make it easier to manage groups within your organization. You can now also [assign groups as security groups](https://workspaceupdates.googleblog.com/2021/02/security-groups-now-generally-available.html), [set group membership expiration](https://workspaceupdates.googleblog.com/2021/02/automatic-membership-expiration-google-groups-generally-available.html), and see [indirect membership visibility and membership hierarchies via API](https://workspaceupdates.googleblog.com/2021/01/new-apis-view-google-group-membership-now-generally-available.html). We hope these features make it easier to use groups to meet the access, security, and communication needs of your organization.

### Getting started

- **Admins:** Dynamic groups will be available to all eligible users with group create and user read [privileges](https://support.google.com/a/answer/1219251). To get started, go to *[Admin console > Directory > Groups](https://admin.google.com/ac/groups)* or use the [Cloud Identity API](https://cloud.google.com/identity/docs/reference/rest). Read our documentation to [learn more about managing dynamic groups](https://cloud.google.com/identity/docs/concepts/overview-dynamic-groups).
- **End users:** Not available to end users

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on February 17, 2021

### Availability

- Available to Google Workspace Enterprise Standard, Enterprise Plus, Education Plus, and Cloud Identity Premium customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, and Education Fundamentals, or G Suite Basic, Business, and Nonprofits customers
