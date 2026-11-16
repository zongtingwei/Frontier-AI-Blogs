# Sync users and groups from an Azure Active Directory using Directory Sync

Source: https://workspaceupdates.googleblog.com/2023/07/sync-azure-active-directory-users-groups-using-directory-sync.html

### What’s changing

Google Workspace Admins can now use [Directory Sync](https://support.google.com/a/topic/10343447) to sync users and groups from Azure Active Directory. Directory Sync is an alternative to Google Cloud Directory Sync (GCDS), which admins can use to synchronize user and group data with their Google Cloud directory without the need to manage on-prem hardware and deployments.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh2x7oOm6eEloGF_DLmH4UaATpsBUltHmWXUcX1-ECNUyOZtzdZnoM_NSMiTlQnDC20K2LOAT5s1A6oa2vBg_ludmjAA_UZ-DndfoXwqSK8Ta1P14B2LXKd1TUaBoIy53R0-e5CtpphRCmsY0IKTuSSmjhpiFbzG5Su8CQon-V2TmzLj04pX9Ndzdz6uZo/w640-h314/unnamed.png)

Directory Sync is available in open beta, which means no beta sign-up or registration is required. Please read more about [Directory Sync](https://support.google.com/a/topic/10343447) and  [its features](https://support.google.com/a/answer/10342938) to determine if it best suits your needs.

### Additional details

Admins can add up-to one Azure Directory connection to sync users and groups information to the Google Cloud Directory. On your Microsoft Azure Active Directory side,  [Global Administrator privileges](https://learn.microsoft.com/en-us/azure/active-directory/roles/permissions-reference) are required for using this feature — this is so that full user profiles, groups, and group memberships can be “read” through in order to sync these objects into the Cloud Directory.

### Getting started

- **Admins:**
- To use the Directory Sync beta, go to *Admin console > Home > Directory > Directory Sync*. No beta sign up or registration is required.
- You can delegate the ability to manage Active Directory with the new Directory Sync admin user role. Use our Help Center to learn more about [using the new Directory Sync](https://support.google.com/a/topic/10343447).
- **End users:** No end user impact

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on July 26, 2023

### Availability

- Available to all Google Workspace customers and Cloud Identity customers
