# Granular OAuth consent in web apps and Google Workspace add-ons 

Source: https://workspaceupdates.googleblog.com/2025/11/granular-oauth-consent-in-webapps.html

### What’s changing

Earlier this year,  we launched an improved version of the OAuth consent screen to the [Apps Script IDE](https://workspaceupdates.googleblog.com/2025/01/granular-oauth-consent-in-google-apps-script.html) and unpublished web apps and Google Workspace add-ons that allows users to specify which individual scopes they would like to authorize for that script. For example, if a script requests access to a user’s Google Sheets and Forms files, and the user only intends to use the script with Sheets files, they can decide to only allow access to their spreadsheets and not their forms.

| ![This screenshot shows the new OAuth consent screen, which lets the user provide consent for a subset of the requested OAuth scopes.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgOYdlro3udVqLv8LDznMZr0Zsat5sAF_LEwXhjTflWz1d8HBjoQ3_UtcMIoeJ26mqI3fKojsCpYgPZUzOj-qO4VaIKXD8xxhspB8S8xBt6k7EPcQplWELuLFjc3IkGhcLL8jxVsOi7g-wOar49q4eFeYhNg5tIun2ZSOA2tC_JRKMIJAP2JbXQNgYoM1MK/w398-h640/This%20screenshot%20shows%20the%20new%20OAuth%20consent%20screen,%20which%20lets%20the%20user%20provide%20consent%20for%20a%20subset%20of%20the%20requested%20OAuth%20scopes..png) | 
| This screenshot shows the new OAuth consent screen, which lets the user provide consent for a subset of the requested OAuth scopes. | 

We’re excited to announce that this more granular OAuth consent screen will be expanding to an additional Apps Script execution type. Soon, published [web apps](https://developers.google.com/apps-script/guides/web) and [Google Workspace add-ons](https://developers.google.com/workspace/add-ons/how-tos/building-workspace-addons) powered by Apps Script, including Chat apps built as add-ons, will also present users with this more granular consent screen when requesting an OAuth grant. This will allow users to provide partial OAuth consent when authorizing new applications built on these platforms. A reminder that this also includes reconsenting to applications when [OAuth grants expire](https://developers.google.com/identity/protocols/oauth2#expiration).

### Additional details

To prepare for the release of this new consent flow, we suggest that web apps and Google Workspace add-ons developers refer to the [ScriptApp](https://developers.google.com/apps-script/reference/script/script-app) and [AuthorizationInfo](https://developers.google.com/apps-script/reference/script/authorization-info) classes. These allow Apps Script developers to programmatically interact with the scopes granted for a script. This allows developers to put in such safeguards as short-circuiting a script execution if not all scopes are granted. For more information, refer to the developer [documentation](https://developers.google.com/apps-script/concepts/scopes#handle-granular). To test these changes, please see the documentation on testing [web apps](https://developers.google.com/apps-script/guides/web#test_a_web_app_deployment) and [Google Workspace add-ons](https://developers.google.com/workspace/add-ons/how-tos/testing-workspace-addons#install_an_unpublished).

### Getting Started

- **Admins:** There is no admin control for this feature.
- **Developers and end users:** 
- This new consent screen will only be used for new OAuth scope grants. Pre-existing scope grants **will not be affected**, so no action is required by users on scripts they’ve already authorized.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on January 7, 2026

### Availability

- Available to all Google Workspace customers and Workspace Individual subscribers
