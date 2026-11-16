# Stronger protection for additional sensitive actions taken in Gmail

Source: https://workspaceupdates.googleblog.com/2023/08/stronger-protections-for-sensitive-gmail-actions.html

### **Update**


### **\[September 28, 2023\]** Rollout has resumed. **\[September 8, 2023\]** We have paused rollout for this feature while we evaluate performance and quality. We will provide an update once rollout resumes.


### What’s changing

Last year, we [introduced stronger safeguards](https://workspaceupdates.googleblog.com/2022/08/stronger-protection-for-sensitive-account-actions.html) around sensitive actions taken in your Google Workspace accounts. We’re extending these protections to sensitive actions taken in Gmail, specifically actions related to:

- **Filters:** creating a new filter, editing an existing filter, or importing filters.
- **Forwarding:** Adding a new forwarding address from the Forwarding and POP/IMAP settings.
- **IMAP access:** Enabling the IMAP access status from the settings. (Workspace admins control whether this setting is visible to end users or not)

When these actions are taken, Google will evaluate the session attempting the action, and if it’s deemed risky, it will be challenged with a “Verify it’s you” prompt. Through a second and trusted factor, such as a 2-step verification code, users can confirm the validity of the action. If a verification challenge is failed or not completed, users are sent a “Critical security alert” notification on trusted devices.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEipTY1tfmdESXwYcSvNMYsgpSM8Vwiss40KRKQYEf9vcDwqiLBf-aM1yRUaGuWMWJln_FmAEvBdweP9T3q9ctqJim-VNCfyvrPIpzDPHTvV0WCn5xzj0JNADiENJCRQLflfgSs00ESzXoWU-MAqbuC2sIWruuYue0v45RO1L5aYLHQ6anNYMwxmU8C37ko/s320/unnamed%20(4).png>)

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhoTK4BHPyrfMC-leWn2cbFqFKE2U-yxEGmcgz-u9KEKiBu2gUYAeL-hlsM2u5GR9fYZbyNXDpCujb27dbBCS5wUWBfRj7Ck8kcaO8jiu8lzL48XVKxxG80JmzobgfZ2MnJfPNzQEcHUKSrE7PXn8bhaBU7LZOD-TqRh2Fz_bFYdKYbdyHaSxb8aYBDIaA/w219-h265/unnamed%20(3).png>)

*If a risky action is taken, you'll be prompted with a "Verify it's you" challenge.*

### Additional details

Note that this feature only supports users that use Google as their identity provider and actions taken within Google products. [SAML](https://support.google.com/a/answer/6262987) users are not supported at this time. See below for more information.

### Getting started

- **Admins:** Visit the Help Center to learn more about [protecting Google Workspace accounts with security challenges](https://support.google.com/a/answer/6002699), [verifying a users identity](https://support.google.com/a/answer/6002699), and [temporarily turning off the login challenges](https://support.google.com/a/answer/2537800?hl=en#zippy=%2Ctemporarily-turn-off-a-login-challenge).
- **End users:** There is no end user setting for this feature, you'll see "[Verify it’s you](https://support.google.com/accounts/answer/7162782)" challenges if an account action is deemed risky. We recommend that you [enable 2-step verification](https://support.google.com/accounts/answer/185839) if you haven’t already.

### Rollout pace

- [Rapid Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on August 23, 2023
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1-3 days for feature visibility) starting on September 6, 2023

### Availability

- Available to all Google Workspace customers and users with personal Google Accounts
