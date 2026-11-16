# Disable SMS or voice codes for 2-Step Verification for more secure accounts

Source: https://workspaceupdates.googleblog.com/2019/03/more-control-over-2-step-verification-security-phone-sms.html

### What’s changing

We’re adding an option for admins to disable telephony options as
[2-Step Verification](https://support.google.com/a/answer/175197)methods for G Suite accounts in their domain. This option will prevent their users from using SMS and voice codes for 2-factor authentication.

### Who’s impacted

Admins only
### Why you’d use it

There are many forms of 2-Step Verification—from text (SMS) message codes, to the Google Authenticator app, to hardware second factors like security keys. And while any second factor will greatly improve the security of your account, we’ve long advocated the use of security keys for those who want the strongest account protection.
As awareness of the potential vulnerabilities associated with SMS and voice codes has increased, some admins asked us for more control over the ability to use phone-based 2-Step Verification methods within organizations. The present release does just that - admins get a policy that can enforce the use of multi-factor authentication without permitting SMS and voice verification codes.

This new policy gives admins more control over the security methods used in their domain, and increases the security of user accounts and associated data.

### How to get started

- **Admins:** Apply the new policy by changing the setting at *Admin console > Security > Advanced security settings > Allowed two step verification methods*.
- **End users:** No action needed unless admin changes configuration.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiDlW07vrAbc_fQr0NETwTo-RtVrpYqy9XEEfdtwiMWupIy1CelIbNez0GYRR4kL2WLxYE-nE0DiPUHWRbmReoYctqozzgoWrO9szdGbH_z4hEH7fSjgW2XzrElzdkK-Rj5CLkuR668IgQ/s640/2SV+options+for+G+Suite.png)

*2-factor authentication options in the G Suite Admin console*

### Additional details

**How users can configure 2-Step Verification once the policy is enforced**

Users with the new policy applied will not be able to add SMS or voice based codes as an option - either when enrolling in 2-Step Verification for the first time or later at myaccount.google.com. A user enrolling in 2-Step Verification for the first time will see the screen below. This first provides an option to set up Google Prompt, as well as ‘Choose another option’ which will let them add a Security Key instead.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj_t-eT8_qp8qAWIvJoeCjyv18559c16DH3uJUqy_nyTbVKAbuMcLpuFwEIScYaZpX3rNvhMYpf5UU9TgZb56vl0hPlVIrhpj7XtfD5IiVbBvpYAKuYkpeK_PFCehoL0VvPNlYD0YcYwoA/s400/User+2SV+screen.png)

**Avoid user sign-in issues**

Users affected by the new policy who have SMS/Voice as the only 2SV method on their account will not be able to sign in. To avoid this lock-out situation, see our Help Center to get tips for how to

[ensure a smooth transition to an enforcement policy](https://support.google.com/a/answer/9176657#ensure).

### Helpful links

### Availability

**Rollout details**

- [Rapid Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on March 14, 2019.
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on March 14, 2019

**G Suite editions**

Available to all G Suite editions

**On/off by default?**

The new policy is not enabled by default. Admin needs to explicitly choose to apply this policy on a OU / Group basis, like the other existing 2SV enforcement policies.

**Stay up to date with G Suite launches**
