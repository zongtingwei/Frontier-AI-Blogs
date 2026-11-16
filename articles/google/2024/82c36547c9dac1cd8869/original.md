# Control whether your users can add account recovery information with two new admin settings

Source: https://workspaceupdates.googleblog.com/2024/12/new-admin-settings-account-recovery-information.html

### What’s changing

We’re launching two new settings that will allow admins to control whether their users can [add recovery email information and phone information](https://support.google.com/accounts/answer/183723) to their Google Workspace account.

By default, the ability to add a recovery email or phone number is **ON** for most Workspace users and K-12 super admins, but it should be noted that:

- Adding email and phone recovery information is **OFF** by default for K-12 users.
- Phone number recovery collection is **always enabled for super admins** regardless of whether it’s disabled in the admin console.

Any changes admins make to these settings will overrule the existing organizational unit (OU) settings, except for super admins as stated above.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiCXpBcNlAqnGu-QOOT0ChjyXWgDQ6pzcoKzOkB0jCGpsKP_sQMhZ2F8Rfw5eTGpbFz14av3OmoAw0TEHlGz4czMAu-HXQk_yMgPA-L7mH0ynrNf9q6Ne-TvRHBRK9NoHdRf5-IvSXDHIEJKiL8YmA_q11X7zQP2S1xI4w5c3q8Jntt4i4-McYZtYMwr5Y/s16000/unnamed%20(5).png>)

*Security > Account Recovery > Recovery information*

### Who’s impacted

Admins and end users

### Why it’s important

Adding recovery information to your account is helpful for keeping users’ accounts more secure, recovering users’ accounts as well as evaluating security related events, such as risky logins or re-authentication attempts. However, we know that there are a variety of reasons that customers would want to prevent their users from doing so. For example, turning recovery information off can help customers stay compliant with local privacy regulations, such as GDPR. Or admins can opt to [add recovery information themselves](https://support.google.com/a/answer/3033063). This update gives admins the control to decide which configuration makes the most sense for their users.

### Getting started

- **Admins:** 
- These settings  can be configured  at the OU and group level in the Admin console at *Security > Account Recovery > Recovery information*. Visit the Help Center to learn more about allowing your users to [add email or phone number recovery information to their account](https://support.google.com/a/answer/15626761).
- Note that these settings are not applicable if you’re using [single sign-on (SSO)](https://support.google.com/a/answer/12032922) with a third-party identity provider or [password sync](https://support.google.com/a/answer/11237034).

- **End users:** Whether you can [add recovery email or phone information to your Google Workspace account](https://support.google.com/accounts/answer/183723) depends on your admin configuration.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on December 18, 2024

### Availability

- Available to all Google Workspace customers
