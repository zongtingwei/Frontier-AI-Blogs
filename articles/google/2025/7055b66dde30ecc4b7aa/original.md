# Protect sensitive Google Vault actions with multi-party approvals

Source: https://workspaceupdates.googleblog.com/2025/12/protect-vault-actions-multi-party-approvals.html

### What’s changing

We are extending multi-party approvals (MPA) to Google Vault. Last year, we [launched MPA](https://workspaceupdates.googleblog.com/2024/04/multi-party-approvals-for-sensitive-admin-actions.html) to protect customers from malicious actors taking sensitive admin actions by requiring that one admin must approve certain actions initiated by another.

Going forward, admins can configure multi-party approvals for the following sensitive Google Vault actions:

- **Google Vault: create export:** Requiring approval before a search query can be exported.

When enabled, if an admin attempts to perform these actions in the Vault interface, they will see a "Multi-party approval required" prompt. The action will not be executed until a separate, authorized administrator reviews and approves the request within the Admin console.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiSbc7EshfovGA-wKQlTxEr5JE4V3JN1LSeWOSINUVee_gsYKYuB1CUsRe4mucYPsK7uZzct58HMKQFQscaH8VljX1imJ3iJ-qbQPt-KrStUJTL8N_r-_W8-vZmLtvAafmWYVXvrIHKywNNrSM27JSqJqV5uIDvFl0doeL2nRiV3ugF2iulDmYf76NQnUny/s16000/Protect%20sensitive.png)

Vault admins have access to highly sensitive actions, including the ability to search and export specific sensitive user data or large amounts of data across an entire domain.

Multi-party approval adds an extra layer of security for these sensitive actions by ensuring no sensitive action happens in a silo and, most importantly, helps prevent unauthorized or accidental changes from being made. This dual-authorization mechanism significantly reduces the risk of unauthorized or malicious actions, such as a bad actor attempting to exfiltrate confidential information or perform unapproved data deletions.

### Additional details

- **Request workflow:** Once a request is submitted, approvers (super admins or delegated admins with the multi-party approval role) receive an email notification.
- **Expiration:** Requests expire after three days if not approved.
- **Granular control:** Admins can choose to enable MPA specifically for Vault actions without enforcing it on other settings, or vice versa, via the [Multi-party approval settings page](https://support.google.com/a/answer/13790448).
- **Delegation:** Super admins can delegate the responsibility of approving these requests to other leaders using the "Multi-party approval" system role.
- **API:** Multi-party approval will not be required for exports triggered via the API and should not impact downstream automation via the API.

### Getting started

- **Admins:** This feature is available for eligible Workspace customers with two or more super admin accounts. Multi-party approval for Vault exports is OFF by default and can be turned on in the Admin console. Visit the Help Center to [learn more.](https://support.google.com/a/answer/13790448)

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now

### Availability

Available to Google Workspace

- Enterprise Standard and Plus
- Enterprise Essentials Plus
- Education Standard and Plus

### Resources

- Google Vault Help: [Getting Started with Vault Search and Export](https://support.google.com/vault/answer/6161352?hl=en&ref_topic=2739742&sjid=17122790976614365151-NC)
