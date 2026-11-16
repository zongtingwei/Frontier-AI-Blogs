# Configure member restrictions for groups, now generally available

Source: https://workspaceupdates.googleblog.com/2021/12/configure-member-restrictions-for-groups.html

### Quick launch summary

In October 2021, we announced an [open beta](https://workspaceupdates.googleblog.com/2021/10/membership-restrictions-google-groups-.html) for group level controls that allow admins and end users who are group owners to restrict group memberships based on internal or external members and member type (service account, user, group). This feature is now generally available.

Member restrictions allow admins and end users who are group owners to limit group inclusion in several important ways:

- Restrict group membership to only Internal or external members of an organization
- Restrict by Member type - e.g. service accounts, users, and other groups.

The [Cloud Identity Groups Memberships API](https://cloud.google.com/identity/docs/reference/rest/v1/groups.memberships#state) can be used to check the state of memberships, which makes finding violating memberships easier

[See the original announcement for more information.](https://workspaceupdates.googleblog.com/2021/10/membership-restrictions-google-groups-.html)

### Getting started

- **Admins:** Visit the Help Center to learn more about [applying member restrictions on groups](https://support.google.com/a/answer/11192679) and use our API documentation to learn more about [managing group restrictions with the Cloud Identity API](https://cloud.google.com/identity/docs/reference/rest/v1/groups#getsecuritysettings).
- **End users who are group owners and managers:** Use this guide to learn more about [setting and viewing Group restrictions using the Cloud Identity API](https://cloud.google.com/identity/docs/reference/rest/v1/groups#getsecuritysettings).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now to all users.

### Availability

- Available to Google Workspace Enterprise Standard, Enterprise Plus, Education Plus, and Cloud Identity Premium customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Education Fundamentals, Frontline, and Nonprofits, as well as G Suite Basic and Business customers

### Resources

- [Google Workspace Admin Help: Restrict group membership](https://support.google.com/a/answer/11192679)
- [Cloud Identity API Documentation: Groups — Update Security Settings](https://cloud.google.com/identity/docs/reference/rest/v1/groups/updateSecuritySettings)
- [Cloud Identity API Documentation: Groups Memberships](https://cloud.google.com/identity/docs/reference/rest/v1/groups.memberships#state)
