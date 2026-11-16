# Granular OAuth consent in Google Apps Script IDE executions

Source: https://workspaceupdates.googleblog.com/2025/01/granular-oauth-consent-in-google-apps-script.html

### What’s changing

Google offers a wide variety of APIs that Google Apps Script developers can use to build features for Google users. The data access that these APIs can reference is governed by the [OAuth scopes](https://developers.google.com/apps-script/concepts/scopes) of each Workspace application, which users are required to authorize before a script can run. Historically, the OAuth consent screen has asked the user to authorize all of the necessary OAuth scopes to run a given script.

![This screenshot shows the current OAuth consent screen, which requires the user to authenticate all or none of the requested OAuth scopes.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEguq-J8xbeYGZOcjUcqBOPAyRoeUcTLrzrl-xwRYGdYwFtKOv7LMO9ipgJF9_9MQXDWW0YTrb3hjdLTtP6L1BhN63M6iUnsN0shFpLaB_ICq-83sGnyi4oePtCfF5NigGpOVcAytuAYM07ISvXCiHkft07n625g9b-9D8hXAyUpF9-XJdg8mX8EQGmO8N4/w300-h400/This%20screenshot%20shows%20the%20current%20OAuth%20consent%20screen,%20which%20requires%20the%20user%20to%20authenticate%20all%20or%20none%20of%20the%20requested%20OAuth%20scopes.png)

*This screenshot shows the<u>old</u> OAuth consent screen, which requires the user to authenticate all or none of the requested OAuth scopes.*


Starting today, the OAuth consent screen will now let users specify which individual OAuth scopes they would like to authorize. For example, if a script requests access to a user’s Sheets and Forms files, and the users only intends to use the script with Sheets files, they can decide to only allow access to their spreadsheets and not their forms. This affords users the benefit of more granular control over what data their 3P applications are allowed to access.

![This screenshot shows the new OAuth consent screen, which lets the user provide consent for a subset of the requested OAuth scopes.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj6PtAOBzHxLZTeaYTFY4G-DLf180eMY2qVeQxiy0RmjSFQ-AoFMCINPZ_d6LHSjKVZrXFWgFJ0MtYdbg3k-JD_YnBCikhOzW8czfEtn1vtwpCtgVv8tZvUkcEpJxFqV0Nrxh1nGiN2xTewufXhNqCdcf_dHUcjDsTt6FjEXWnjtpEt_prgRCBJ0mAzGy0/w249-h400/This%20screenshot%20shows%20the%20new%20OAuth%20consent%20screen,%20which%20lets%20the%20user%20provide%20consent%20for%20a%20subset%20of%20the%20requested%20OAuth%20scopes.png)

This screenshot shows the <u>new</u> OAuth consent screen, which lets the user provide consent for a subset of the requested OAuth scopes.

### Additional details

To complement the release of this new consent flow, we’re also adding methods to the [ScriptApp](https://developers.google.com/apps-script/reference/script/script-app) and [AuthorizationInfo](https://developers.google.com/apps-script/reference/script/authorization-info) classes that let Apps Script developers programmatically interact with the scopes granted for a script. [Refer to the developer documentation](https://developers.google.com/apps-script/reference/script/script-app) for more information.

After a user grants permission to a script, Apps Script might request OAuth consent again in the following cases:

- The user, who has granted consent to a subset of the requested OAuth scopes, tries to run a part of the script that was not previously authorized.
- The script is updated in such a way that it requires permission for additional scopes.
- The user revoked access to the script from their [Google Account settings.](https://myaccount.google.com/connections)

All past execution failures will be logged in the execution history. Each OAuth failure will contain a hyperlink that users can use to provide the permissions that were missing.

### Getting Started

- **Admins:** There is no admin control for this feature.
- **Developers and end users:** 
- Granular OAuth consent is only available for scripts that have finished migrating to the V8 runtime. If you would like to utilize granular consent on one of the few remaining Rhino scripts, you can manually migrate to V8 by following [these instructions.](https://developers.google.com/apps-script/guides/v8-runtime/migration)
- This new consent screen will only be used for new OAuth scope grants. Pre-existing scope grants <u>will not be affected</u>, so no action is required by users on scripts they’ve already authorized.
- The new consent screen will be launched first to the Apps Script IDE (i.e. executing a script directly from Apps Script). The consent screen will launch to the remaining surfaces in the future:
- Google Ads Script
- Macro executions
- Trigger executions
- Web app executions
- API Executions
- Chat apps
- Add-ons

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Extended rollout (potentially longer than 15 days for feature visibility) starting on January 8, 2025, with expected completion by January 24, 2025

### Availability

- Available to all Google Workspace customers and Workspace Individual Subscribers

### Resources

- [Developer Documentation: Migrating scripts to the V8 runtime](https://developers.google.com/apps-script/guides/v8-runtime/migration)
- [Developer Documentation: Class ScriptApp](https://developers.google.com/apps-script/reference/script/script-app)
