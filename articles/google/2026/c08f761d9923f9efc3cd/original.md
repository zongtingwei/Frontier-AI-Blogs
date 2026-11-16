# Granular OAuth consent in Google Chat apps

Source: https://workspaceupdates.googleblog.com/2026/01/granular-oauth-consent-google-chat-apps.html

### What’s changing

We [recently announced](https://workspaceupdates.googleblog.com/2025/11/granular-oauth-consent-in-webapps.html) that Chat apps built as Google Workspace add-ons using Apps Script would begin supporting a more granular OAuth consent screen this month. OAuth consent is needed by an app when the app is accessing user data or performing actions on a user’s behalf. With this new feature, users can now choose the specific data that the app can access.

Building on the [previous update](https://workspaceupdates.googleblog.com/2025/11/granular-oauth-consent-in-webapps.html), we’re introducing this granular OAuth consent for all types of Chat apps using Apps Script, not just those built as Workspace add-ons, starting on January 20, 2026. Please refer to our [developer documentation](https://developers.google.com/workspace/chat/authenticate-authorize-granular-oauth-permissions) for more details.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgfsxwegrRg8fhSWg0Ip4TBaPucg5Bk80e-lRNKbzxpCAYI8oZhHFS0JThLOb0_6Ala622zEZmuldIghg9SejQQ0hsYG0KACdC4fOB9ge1z-_5NP8QQMjJYOkDYh2Bhg_WG1og3MkzZmsLYr_QNx0buR3q1VQITkGiZe3fj_cBaUfEge_CGIWulh3JHEzFh/s16000/A%20user%20can%20now%20choose%20the%20specific%20data%20that%20the%20app%20is%20allowed%20to%20access.%20.png) | 
| A user can now choose the specific data that the app is allowed to access. | 

### Getting started

- **Admins:** There is no admin control for this feature.
- **Developers and end users:** This new consent screen will only be used for new OAuth scope grants. Pre-existing scope grants **will not be affected**, so no action is required by users on Chat apps they’ve already authorized. Developers should review the [developer documentation](https://developers.google.com/apps-script/concepts/scopes#handle-granular) to learn how to handle granular consent for Google Chat apps.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on January 20, 2026

### Availability

- All Google Workspace customers, Workspace Individual subscribers, and users with personal Google accounts can use Chat apps
- All Google Workspace customers can develop Chat apps

### Resources

- Google Workspace Updates Blog: [Granular OAuth consent in web apps and Google Workspace add-ons](https://workspaceupdates.googleblog.com/2025/11/granular-oauth-consent-in-webapps.html)
- Google Workspace Updates Blog: [Granular OAuth consent in HTTP Google Workspace add-ons](https://workspaceupdates.googleblog.com/2025/05/granular-oauth-consent-in-http-google-workspace-add-ons.html)
- Developer documentation: [Authenticate and authorize Chat apps and Google Chat API requests](https://developers.google.com/workspace/chat/authenticate-authorize)
- Developer documentation: [Authenticate as a Google Chat app](https://developers.google.com/workspace/chat/authenticate-authorize-chat-app)
- Developer documentation: [Manage granular permissions in Apps Script](https://developers.google.com/apps-script/concepts/scopes#handle-granular)
