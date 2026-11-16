# Personal information cards and Contacts sidebar will now display the organization name

Source: https://workspaceupdates.googleblog.com/2024/05/organization-name-now-displayed-in-personal-info-cards-contacts-sidebar.html

### What’s changing

Starting **May 28, 2024**, the [organization name](https://developers.google.com/admin-sdk/directory/reference/rest/v1/users#User.FIELDS.organizations) and department will be displayed on personal information cards and in the Contacts sidebar. This information provides helpful context about the people you’re interacting with and displaying this additional information will help you learn more about who you’re collaborating with, and more.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhhy9T4FHp_Gey_6BFY0F4IBQePIsyIMIGsR4229qERkIlYtZG4ylJpmkj8Xi2JyjD5FZdPXAOrzdb7euOJN_ei8qnC3Leey0VqTA7g0CXpUkv6Su5YUhCcB1Vld6fKQUrMP2FCbjtViFu8_jImcpjqF37DtEodWRcpz5FCmrCecz7HiBNmAuRjm_6HqZA/s16000/unnamed%20(1).png>)

### Getting started

- **Admins:** 
- **Admins** can [populate user data](https://support.google.com/a/answer/6191788) via the [Admin console](https://admin.google.com) or via the Admin SDK API with the [list](https://developers.google.com/admin-sdk/directory/reference/rest/v1/users/list) and [update](https://developers.google.com/admin-sdk/directory/reference/rest/v1/users/update) commands. You can also visit the Help Center to learn more about [adding information to a user’s Directory profile](https://support.google.com/a/answer/6191788).
- **Important note:** Some customers may have set both organization name and organization department for their users, where department includes the organization name. We have notified impacted customers via email, but we recommend that you check your settings and update your users’ organization department to prevent duplicate organization names from showing. You can do this via the [Admin console](https://admin.google.com) or via the Admin SDK API with the [list](https://developers.google.com/admin-sdk/directory/reference/rest/v1/users/list) and [update](https://developers.google.com/admin-sdk/directory/reference/rest/v1/users/update) commands.
- **End users:** End users: You can view this information within Google Contacts ([contacts.google.com](http://contacts.google.com)), while hovering over a user, or from the Contacts sidebar.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on May 28, 2024

### Availability

- Available for all Google Workspace customers
