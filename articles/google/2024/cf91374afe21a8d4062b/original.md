# Available in open beta: configure third-party apps by select API scopes

Source: https://workspaceupdates.googleblog.com/2024/08/configure-third-party-apps-by-select-api-scopes-open-beta.html

### What’s changing

When your users sign in to third-party apps using the "Sign in with Google" option (single sign-on) or use OAuth to share their data with those apps, you can control what access those apps have to your organization’s Google data using [app access controls](https://support.google.com/a/answer/7281227).

Admins currently can configure the third-party apps as “Trusted”, giving them access to all OAuth scopes or as “Limited”, giving them access to scopes only from Google services which are not restricted. Beginning today, we’re giving admins another layer of granular control for third-party apps. Specifically, you can now configure apps to be limited by selected [OAuth 2.0 Scopes for Google APIs](https://developers.google.com/identity/protocols/oauth2/scopes), such as [Drive](https://developers.google.com/identity/protocols/oauth2/scopes#drive) or [Gmail](https://developers.google.com/identity/protocols/oauth2/scopes#gmail) scopes. This helps ensure that these apps do not gain additional access without admin consent based on new API scopes that they might request in the future, keeping data access limited to only what is deemed absolutely necessary by admins.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh45tQRhNId5F_s2QQLIrzQwUsqPfK_UvXkHe83Yq16G0N2QPt-Ne7F6it63NYXg4A8MaecYaBVLVdaV8-eKdhQ00LnVEGc5Juws8vzcfL3C6KbgTcMjyVB9fid1xn_MsqZdvd1s-jroXTourVeP06NDSC0k6GOi-rdxYyDsl7mtTo2WFeU7C2VcGhpR-E/s16000/unnamed.png)

### Getting started

- **Admins:** To manage app access, in the Admin console navigate to *Security > API Controls > App Access Controls*. Visit the Help Center to learn more about [controlling which third-party & internal apps access Google Workspace data](https://support.google.com/a/answer/7281227).

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now.

### Availability

- Available to all Google Workspace customers, as well as Cloud Identity Free and Premium customers
