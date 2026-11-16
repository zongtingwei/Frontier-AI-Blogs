# Google Cloud Directory Sync now complies with your conflicting accounts management settings

Source: https://workspaceupdates.googleblog.com/2024/09/google-cloud-directory-sync-complies-with-conflicting-account-mgmt-settings.html

### What’s changing

When [Google Cloud Directory Sync](https://support.google.com/a/answer/106368) (GCDS) attempts to create new users, it may encounter unmanaged accounts that conflict with the accounts it’s attempting to create. In these instances, GCDS will now comply with the [conflicting accounts management settings](https://support.google.com/a/answer/11112794) specified in the Admin console. This update helps reduce the time spent migrating user accounts to business accounts, helping to accelerate the adoption of Google Workspace and Google Cloud. Visit the Help Center for specific information on [how GCDS will handle conflicting accounts based on your configured settings](https://support.google.com/a/answer/15280350).

### Getting started

- **Admins:** Google Cloud Directory Sync will automatically respect your existing Admin console settings for handling conflicting unmanaged accounts. We do not recommend turning this feature off in GCDS, rather you should configure these settings as you see fit in the Admin console. Visit the Help Center to learn more about [handling conflicting unmanaged accounts with Google Cloud Directory Sync](https://support.google.com/a/answer/15280350), as well as [unmanaged accounts in general.](https://support.google.com/a/topic/7042002) 
- **End users:** Depending on your admin configuration:
- You’ll be invited to transfer your account — if accepted, your admin will have the ability to manage your account.
- If you do not accept the request, your admin may replace your unmanaged account with a managed one. In that case, you’ll receive a new @gmail.com address and retain your content in this unmanaged, personal Google account.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now.

### Availability

- Available for all Google Workspace customers
