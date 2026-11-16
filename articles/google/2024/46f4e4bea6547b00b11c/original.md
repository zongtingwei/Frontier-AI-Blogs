# Available in open beta: the Groups Admin role can now be provisioned for specific group types

Source: https://workspaceupdates.googleblog.com/2024/02/provision-groups-admin-role-for-specific-group-types-open-beta.html

### What’s changing

The [Groups Admin](https://support.google.com/a/answer/2405986) role can now be assigned for security groups or non-security groups. Previously, those with the Groups Admin role had access to all groups within an organization. This change gives administrators more granular delegation of group admin responsibilities, helping limit access to the most sensitive groups to only those who absolutely need it.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEisHNufyYQwH-3ulZetDkGkRcbl1Fkb1DNfG-Vs6RwddDHekEHi-YOP7wZfpMvhtp6atmc_8-hbcw7B2fkuWrl4krEk_mGoX-Mv_JWryaVENwMRWOIV83N8RVlUfggQGldAoyuEXtBjHDcUkAKSpF8xGHSKh6pDFNyht2WE2gjRmtBAaFY19K4RR6vGhx0/s16000/groups.png)

This feature is available in open beta, which means no additional sign-up is required to use the feature.

### Getting started

- **Admins:** 
- You can assign a group as a security group through the [Cloud Identity Groups API](https://gsuiteupdates.googleblog.com/2020/08/new-api-cloud-identity-groups-google.html) or the [Admin Console](https://support.google.com/a/answer/10607394?hl=en), and then manage these groups through the [Admin SDK Groups API](https://developers.google.com/admin-sdk/directory/v1/reference/groups), the [Admin console](https://support.google.com/a/answer/9007750), or the [Cloud Identity Groups API](https://gsuiteupdates.googleblog.com/2020/08/new-api-cloud-identity-groups-google.html). See our API documentation to learn how to [update a Google Group to a security group](https://cloud.google.com/identity/docs/how-to/update-group-to-security-group).
- Visit the Help Center to learn more about the [Groups Admin role](https://support.google.com/a/answer/2405986), [assigning specific admin roles](https://support.google.com/a/answer/9807615), and [prebuilt administrator roles](https://support.google.com/a/answer/2405986).
- **End users:** There is no end user impact or action required.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on February 26, 2024

### Availability

- Available to Google Workspace Enterprise Standard, Enterprise Plus, Education Plus, and Education Standard customers
