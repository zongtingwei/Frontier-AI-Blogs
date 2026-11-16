# Control session length for Google Cloud Console and gcloud CLI now generally available

Source: https://workspaceupdates.googleblog.com/2021/10/session-length-for-google-cloud-console-login-generally-available.html

### Quick Summary

In 2019, we announced a [beta](https://workspaceupdates.googleblog.com/2019/09/session-length-for-google-cloud-console-login.html) that allows Google Workspace, Google Cloud Platform (GCP), and Cloud Identity admins to set a fixed session duration for specific apps and services. This is now generally available. After the session expires, users will need to re-enter their login credentials to continue to access:

- [GCP Cloud Console](https://cloud.google.com/cloud-console/)
- [gcloud command-line tool](https://cloud.google.com/sdk/gcloud/)
- Any other application that requires Cloud admin scopes

Giving admins more control over how often users need to re-authenticate makes it more difficult for the wrong people to obtain that data if they gain unauthorized access to a device.

### Getting started

- **Admins:** This feature will be **OFF** by default and can be enabled at the OU level. You can find session length controls at *Admin console > Security > Google Cloud session control*. Visit the Help Center to learn more about how to [set session length for Google Cloud services](https://support.google.com/a/answer/9368756).
- **End users:** If a session ends, users will simply need to log in to their account again using the familiar Google login flow.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on October 18, 2021

### Availability

- Available to all Google Workspace customers, as well as G Suite Basic and Business customers, and Google Cloud Identity Free and Premium customers
