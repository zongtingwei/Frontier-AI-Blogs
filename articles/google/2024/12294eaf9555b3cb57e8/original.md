# Now generally available: configure third-party apps by select API scopes

Source: https://workspaceupdates.googleblog.com/2024/12/configure-third-party-apps-by-select-api-scopes-general-availability.html

### What’s changing

Earlier this year, we launched the ability to configure third-party apps by select API scopes to [open beta](https://workspaceupdates.googleblog.com/2024/08/configure-third-party-apps-by-select-api-scopes-open-beta.html). Beginning today, this feature is now generally available.

This update gives admins more granular control. They can limit third-party app access to specific OAuth 2.0 scopes for [Google APIs](https://developers.google.com/identity/protocols/oauth2/scopes), like [Drive](https://developers.google.com/identity/protocols/oauth2/scopes#drive) or [Gmail](https://developers.google.com/identity/protocols/oauth2/scopes#gmail). This prevents apps from gaining additional access without admin consent, even if they request new API scopes in the future. This helps ensure data access is restricted to only what admins deem necessary.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjGM0yTYHOvLwFB5q-oQq2DOzsEcmrADI7NvD0Cme5Z7PZIkThZi_5URn7a8H6ciRkssSqoQKOylK3_0l2vb4ba2bAWDRsBzrPnDpRuQJT_629KL2ImOCTWj8LLXAvVFrc-QbHqynStjsle-CUtt-Z8tkazwc-3AP13hQXZNmN2Em3KwH8DAPpB1IB7k-8/s16000/n1.png)

### Getting started

- **Admins:** To manage app access, in the Admin console navigate to *Security > API Controls > App Access Controls.* Visit the Help Center to learn more about [controlling which third-party & internal apps access Google Workspace data](https://support.google.com/a/answer/7281227).

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) December 3, 2024

### Availability

- Available to all Google Workspace customers, as well as Cloud Identity Free and Premium customers
