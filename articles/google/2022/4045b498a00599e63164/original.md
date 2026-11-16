# Context-Aware Access remediator provides more context for access denials

Source: https://workspaceupdates.googleblog.com/2022/06/context-aware-access-remediator-updates.html

### What’s changing

Admins using [Context-Aware Access](https://support.google.com/a/answer/9275380) can now provide more information to end users when their access is blocked using the user remediation feature. This feature will help end users quickly understand what steps they need to take to re-access Google Workspace.

### Who’s impacted

Admins and end users

### Why it’s important

Context-Aware Access allows admins to assign granular access control policies to apps based on attributes such as user identity, location, device security status, IP address, etc. When a  user or device does not meet the requirements, they will be unable to access the respective apps.

Currently, the only course of action for end users is to contact their admin for further support, which causes unnecessary delay, churn, and support calls. End user remediation will enable admins to provide their users with details about why their [access has been denied](https://admin.google.com/caa/access-denied) and what steps need to be taken to restore access.

Further, once an admin enables remediation, they’ll see a message in the Admin console noting whether remediation is enabled. Each remediation action corresponds to an attribute which is causing access to be denied. Visit the Help Center for a [list of the possible remediation actions](https://support.google.com/a/answer/11560430?hl=en) that may be shown to end users.

### Getting Started

- **Admins:** Admins can apply the new remediation messaging within the Context-aware Access section of the admin UI by navigating to *Security > Context-Aware Access > User Message*. Visit the Help Center to learn more about [allowing users to unblock apps with remediation messages](https://support.google.com/a/answer/11560430?hl=en) in Context Aware Access. ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjhLW-iwv_Bsx1CJqLRsusPxsk3v0dIa2eNgcqHXK6MO8yV6gsyYHV3d0n_dpD2M8qEr-zSLM7Q-5b8uMSw037MViI2FswGgHD3MbUK15OCDq7G7LYtqx5ijjemjtVnUgFiu8HllXh0RRFCBBMykQol9lIEVHgro9yWmrCcsscwzJYYu0VjTTDRhdW9/s16000/1a.png)
- **End Users**: End users will see the following message if they try to access a Google Workspace app when access is not allowed.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on June 6, 2022

### Availability

- Available to Google Workspace Enterprise Plus, Education Plus, and Cloud Identity Premium customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, Education Fundamentals, Frontline, and Nonprofits, as well as legacy G Suite Basic and Business customers
