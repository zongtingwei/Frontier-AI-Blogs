# Use service accounts with Google Groups APIs without domain-wide delegation

Source: https://workspaceupdates.googleblog.com/2020/08/use-service-accounts-google-groups-without-domain-wide-delegation.html

### What’s changing

Service accounts can now have direct access to Groups APIs **without** needing [domain-wide delegation](https://developers.google.com/admin-sdk/directory/v1/guides/delegation) and admin impersonation. This means you can:

- Assign an admin role to a service account using the [Admin SDK roles API](https://developers.google.com/admin-sdk/directory/v1/guides/manage-roles) and [Admin console Roles page](https://support.google.com/a/answer/9807615).
- Use a service account with an admin role to manage groups at a customer level via the [Admin SDK Groups API](https://developers.google.com/admin-sdk/directory/v1/reference/groups) and the [Cloud Identity Groups API](https://gsuiteupdates.googleblog.com/2020/08/new-api-cloud-identity-groups-google.html).
- Use a service account with group owner or manager role (non-admin) to manage groups via the Cloud Identity Groups API.
- See accurate audit logs with service accounts as the actor.

### Who’s impacted

Admins and developers

### Why it’s important

Using service accounts with Groups can help provide sufficient data access for business apps and enable the automation of various admin tasks.

Previously, you had to use [domain-wide delegation](https://developers.google.com/admin-sdk/directory/v1/guides/delegation) and admin impersonation to provide service accounts with sufficient data access. This was a cumbersome process, which could result in overly broad privileges for the service account and audit logs that were hard to interpret.

By enabling direct API access, we’re making it easier to use service accounts to enable critical business apps and processes while making it easier to maintain a strong security and compliance posture.

### Getting started

- **Admins:** This feature will be available by default. You can use new or existing service accounts. Get started with the [setup guide for authenticating with the Groups API](https://cloud.google.com/identity/docs/how-to/setup#auth). Visit our Help Center to learn more about [managing Groups for your organization](https://support.google.com/a/answer/33329), [creating service accounts](https://cloud.google.com/iam/docs/creating-managing-service-accounts), [using the Cloud Identity Groups API](https://cloud.google.com/identity/docs/how-to/setup), or [checking Audit logs in the Admin console](https://support.google.com/a/topic/9027054).
- **End users:** No end user impact.

### Rollout pace

- **API role assignments:** This feature is available now for all users
- **Admin console roles page updates:** [Rapid and Scheduled release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on August 26, 2020
- **Service account API access:** This feature is available now for all users

### Availability

- Available to all G Suite customers
