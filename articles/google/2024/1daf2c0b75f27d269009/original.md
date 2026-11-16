# Now generally available: the Groups Editor & Groups Reader roles can now be provisioned for specific group types

Source: https://workspaceupdates.googleblog.com/2024/12/provision-groups-admin-role-for-specific-group-types-general-availability.html

### What’s changing

At the beginning of the year, we [launched](https://workspaceupdates.googleblog.com/2024/02/provision-groups-admin-role-for-specific-group-types-open-beta.html) the ability to assign the [Groups](https://support.google.com/a/answer/2405986) Editor and Groups Reader roles for security groups or non-security groups in open beta. Beginning today, this feature is now generally available. Groups Admins have access to all groups. The new roles of Groups Editor and Groups Reader offer delegated admin permissions for groups, and can use conditions to limit access to sensitive groups as needed.

### Getting started:

- **Admins:**
- You can assign a group as a security group through the [Cloud Identity Groups API](https://gsuiteupdates.googleblog.com/2020/08/new-api-cloud-identity-groups-google.html) or the [Admin Console](https://support.google.com/a/answer/10607394?hl=en), and then manage these groups through the [Admin SDK Groups API](https://developers.google.com/admin-sdk/directory/v1/reference/groups), the [Admin console](https://support.google.com/a/answer/9007750), or the [Cloud Identity Groups AP](https://gsuiteupdates.googleblog.com/2020/08/new-api-cloud-identity-groups-google.html)I. See our API documentation to learn how to [update a Google Group to a security group](https://cloud.google.com/identity/docs/how-to/update-group-to-security-group).
- Visit the Help Center to learn more about [assigning specific admin roles](https://support.google.com/a/answer/9807615) and [prebuilt administrator roles](https://support.google.com/a/answer/2405986).
- **End users:** There is no end user action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on December 12, 2024

### Availability

Available to Google Workspace:

- **Enterprise** Standard and Plus
- **Education** Plus and Education Standard
