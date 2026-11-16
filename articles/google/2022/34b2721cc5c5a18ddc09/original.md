# New security alerts for highly sensitive changes to Google Workspace configurations

Source: https://workspaceupdates.googleblog.com/2022/06/security-alerts-for-sensitive-workspace-configurations.html

### What’s changing

In the Alert Center, admins will now be notified of select critical and sensitive changes made to their Google Workspace configurations. Specifically, we will issue an alert when any of the following events are surfaced in the audit log:

- **Changes to the primary admin** 
- **SSO profile added:** when a third-party SSO profile has been added and enabled for your organization.
- **SSO profile updated:** when a third-party SSO profile has been updated for your organization.
- **SSO profile deleted:** when a third-party SSO profile has been deleted for your organization.
- **Password reset for super admins:** when a password was reset for a super admin account.

We plan to introduce alerts for more high risk actions over time — we will provide updates here once available.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjLKJnfD7nLwYVnOk0hbk_vLhZaNi5MBNLbrHOZcZaQYOGD9qYl-hT_PzRySRfrJN-9M4Cbrszz77NrLTtogSB0YtPobPCvlyi1QSSq6lvv5dpey4nfZazFYo9Km0MVu1zRoMg77F4eeOg-eH0vUasZkYAfMkJorZjUgzl7zJForc32x8DyLXhDsVI-/s16000/hag1.png)

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiBq4cqF_bMilbFSxQNR2iTncv0aMXtclNX9gb7tm5fqQ1T6wzUYqfjm-B-cQhmyMVJnDWyWtxCxi57067pjphyKC3UsG5na8LDT_gj8Km2GLN6sXFCa_SFpXiMGbIY2ClSbcVxb3rme5OpXBxAkNWEa5LUa2s0BrX5n6dPn3moI4Fl2XC8WTsFAtsS/s16000/hag2.png)

### Who’s impacted

Admins

### Why it’s important

These additional intelligent alerts will closely monitor several sensitive actions, making it easier for admins to stay on top of high risk changes to their environment and potentially malicious actions being taken by bad actors.

For each alert, admins and super admins will receive an email notification with key information regarding the event. Once the alert is received, admins can use the security investigation tool to further investigate the incident.

### 

Getting started

- **Admins:** Alerts and their associated email notifications are ON by default and cannot be turned off.  Visit the Help Center to learn about configuring who should [receive email alerts](https://support.google.com/a/answer/9288157), the [alert center](https://support.google.com/a/answer/9105393) and [viewing alert details](https://support.google.com/a/answer/9104586), and [admin audit logs](https://support.google.com/a/answer/4579579).
- **End users:** There is no end user impact.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) starting on June 28, 2022

### Availability

- Available to all Google Workspace customers, as well as legacy G Suite Basic and Business customers
