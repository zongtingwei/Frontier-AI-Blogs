# Adding support for service accounts in Google Groups

Source: https://workspaceupdates.googleblog.com/2020/08/service-accounts-in-google-groups-beta.html

### What’s changing

We’re adding full support for [service accounts](https://cloud.google.com/iam/docs/creating-managing-service-accounts) in Groups in beta. This builds on our recent announcements of a new [Cloud Identity Groups API beta](https://gsuiteupdates.googleblog.com/2020/08/new-api-cloud-identity-groups-google.html) and the ability to [use service accounts with Groups APIs without domain-wide delegation](https://gsuiteupdates.googleblog.com/2020/08/use-service-accounts-google-groups-without-domain-wide-delegation.html). With this launch, you can now:

- Add service accounts from primary and secondary domains without turning the “Allow external members in the group” setting on.
- See the service account member type on the Groups page and audit logs in the Admin console.
- Add, remove, and manage service account membership via the Admin console and Cloud Identity Groups API.

### Who’s impacted

Admins and developers

### Why it’s important

Groups are a critical tool for customers to manage their G Suite deployment. Many customers use service accounts with Groups to automate user management, manage migrations, and integrate G Suite with other apps, tools, and services.

Until now, it was difficult to use service accounts in groups due to limitations in the functionality. This launch fixes many challenges and makes it easier to use service accounts with groups while increasing security and transparency.

### Additional details

The feature does not affect Admin SDK Group APIs.

### Getting started

- **Admins:** This feature will be available by default. You can use new or existing service accounts. Visit our Help Center to learn more about [managing Groups for your organization](https://support.google.com/a/answer/33329), [creating service accounts](https://cloud.google.com/iam/docs/creating-managing-service-accounts), [using the Cloud Identity Groups API](https://cloud.google.com/identity/docs/how-to/setup), or [viewing the Groups audit log](https://support.google.com/a/answer/6270454).
- **End users:** No impact to end users.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjpY16MoysbZOZQtec1RF-fzQKhKXmpB1I99cXO2igc0ZlDyKY_hRg8TEqsDKA2ow7uK9h4Unzk6nAucQjrA6pbbl9bBcLqHSXC4tfSDj3BIDKtbmtANnJPtjhsPHNqNcgAr1VfDtZkQtE/s640/Service+accounts+in+groups.png)

### Rollout pace

- This feature is available now for all users.

### Availability

- Available to all G Suite customers
