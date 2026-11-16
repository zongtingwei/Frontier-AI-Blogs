# Make specific applications exempt from session length policy

Source: https://workspaceupdates.googleblog.com/2020/11/session-length-cloud-console-update-exempt-apps.html

### What’s changing

Last year, we [launched](https://workspaceupdates.googleblog.com/2019/09/session-length-for-google-cloud-console-login.html) an open beta that enabled Cloud Identity admins to configure a session length (a.k.a. “reauth”) for Google Console and Cloud SDK. Now, we’re enhancing session length controls by allowing you to exempt specific applications from the reauth policy. We hope this will make it easier to roll out this feature in your domain.

### Who’s impacted

Admins

### Why you’d use it

The Google Cloud session control feature applies a session length to Google’s own GCP admin tools, as well as customer-owned and third-party applications that use the cloud-platform scope. When the configured session length expires, the application will require the user to reauthenticate to continue operating, analogous to what would happen if an admin revoked the refresh tokens for that application. The reauthentication requirement can help reduce unauthorized access to sensitive data.

We heard your feedback that there are some scenarios that make it difficult to roll this out. For example, some applications do not gracefully handle the reauth scenario, causing confusing application crashes or stack traces. Some other applications are deployed for server-to-server use cases with user credentials instead of the recommended service account credential, in which case there is no user to periodically reauthenticate. Customers impacted by these scenarios are unable to roll out session controls to any applications as it will cause these apps to work improperly.

This update allows you to add these apps to a trusted list, temporarily exempting the apps from session length constraints, while implementing session controls for all other GCP admin surfaces.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgW2SybxWenumi5VB4bOXnq4Y6vV472pTGhJXOsEDTe9Z9H0bXxOXqVm_85V1BRbDKrN1tAUue8uZo3hcW67LsdryZq2gzHAJFW67jJGtfNZg6SFLiXFBcUk7OVN_2DHlV232dIaYxC31c/w640-h320/admin+console+session+controls+-+old.png)

*The previous session control settings page in the Admin console*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiKv8_CsqL3TaBOBBA1JI6enVF0rVhiRxd4RegnG0iMV2amFTrYr6xvkip21fqL5bnekcDczojmECiLxGO_xrKRvjJVyQfBF1SEIG0xBIGlVUVQcjNboYrlpC-9keoMRsZEDVZUBQRkmT4/w640-h382/admin+console+session+controls+-+new.png)

*The new session control settings page in the Admin console. Note the new “Exempt trusted apps” checkbox.*

### Getting started

- **Admins:** This feature will be OFF by default and can be enabled manually using the “Exempt Trusted apps” setting. For more information on how to review the apps currently requiring cloud-platform scopes, and how to add those apps to the Trusted list, [visit our Help Center](https://support.google.com/a/answer/9368756).
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on Monday, November 23, 2020

### Availability

- Available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, and Enterprise Plus, as well as G Suite Basic, Business, Education, Enterprise for Education, and Nonprofits, and Cloud Identity customers
