# Set user language programmatically with the Directory API

Source: https://workspaceupdates.googleblog.com/2021/12/use-api-to-set-user-language.html

### Quick launch summary

With this launch, you can use Google Workspace Admin SDK Directory API to customize a per user language preference via the user create/update flow.

Previously, the AdminSDK only allowed one customer level language setting that applied to all users, which could then be changed individually [via the Admin console](https://support.google.com/a/answer/4594724), or [by the user](https://support.google.com/accounts/answer/32047). We hope this will make it easier to set up and manage your users at scale.

### Getting started

- **Admins and developers:** No action required. This function is available by default. Use our API documentation to learn more about [using the Directory API to update the ULS](https://developers.google.com/admin-sdk/directory/reference/rest/v1/users#resource).
- **End users:** No end user impact.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on December 9, 2021.

### Availability

- Available to all Google Workspace customers, as well as G Suite Basic and Business customers
