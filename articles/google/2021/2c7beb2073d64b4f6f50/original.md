# Indirect membership visibility and membership hierarchy APIs now generally available

Source: https://workspaceupdates.googleblog.com/2021/01/new-apis-view-google-group-membership-now-generally-available.html

### Quick launch summary

We’re making it easier to identify, audit, and understand indirect group membership via the [Cloud Identity Groups API](https://cloud.google.com/identity/docs/reference/rest). Specifically, we’re making the membership visibility and membership hierarchy APIs generally available. These were previously available in beta.

Using “nested” groups to manage access to content and resources can help decrease duplication, simplify administration, and centralize access management. However, nested groups can create a complex hierarchy that can make it hard to understand who ultimately has access and why. These APIs help provide all of the information you need to understand complex group structures and hierarchies, and can help you make decisions about who to add to or remove from your groups.

See our beta announcement for [more information and use cases for the APIs](https://workspaceupdates.googleblog.com/2020/10/new-apis-view-visualize-google-group-membership.html).

### Getting started

- **Admins and developers:** See our developer documentation for more details on the [Cloud Identity Groups API](https://cloud.google.com/identity/docs/groups) and the [Membership Hierarchy and Visibility API Guide](https://cloud.google.com/identity/docs/how-to/query-memberships).
- **End users:** End users can use the API within the scope they have to create and manage groups. See our developer documentation for more details on [how to use the Cloud Identity Groups API](https://cloud.google.com/identity/docs/groups).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on January 28, 2020.

### Availability

- Available to Google Workspace Enterprise Standard and Enterprise Plus, as well as G Suite Enterprise for Education and Cloud Identity Premium customers.
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, and Enterprise Essentials, as well as G Suite Basic, Business, Education, and Nonprofits customers
