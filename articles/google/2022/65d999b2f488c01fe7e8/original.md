# New delegated VirusTotal privilege in the Alert Center 

Source: https://workspaceupdates.googleblog.com/2022/05/delegated-admin-virustotal-privilege.html

### What’s changing

In 2021, we announced an [integration between the Alert Center and VirusTotal](http://workspaceupdates.googleblog.com/2021/07/virustotal-alert-center-integration-generally-available.html). At that time, any admin who had the Alert Center privilege could access all VirusTotal reports. Now, we’ve added the ability for admins to control who can view VirusTotal reports.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjt9v2wmBVZ69vdNjtvm5TvkHP_IwyOx7ADcxLISadWeTiuq81Tb-XNWwhqYYtdov5K8DXnihFyafczhGh1UJSM-axrJX2arK3hYBT-GshPpuSv5Xe3sIYLlbZCOOMkNRoRsUJqkeTbk12dhqwEoDoCaoAqR-FF9_BnGeTmKqZof6Oo0NdP-n07oOv5/s16000/unnamed%20(1).png>)

**Important note:**Once this feature is rolled out in your domain, some admins may lose access to VirusTotal. If so, super admins will have to re-provision access by going to

*Admin Privileges > View VirusTotal Reports*.

### Who’s impacted

Admins

### Why you’d use it

This change will help ensure only those with proper privileges can view VirusTotal reports regarding sensitive data. The VirusTotal integration provides an added layer of investigation on top of existing alerts, empowering admins to take deeper look into threats and potential abuse, helping them better protect their organization and data. Visit the Help Center to learn more about [using VirusTotal reports in the Alert Center](https://support.google.com/a/answer/10502377).

### Additional details

VirusTotal provides an investigation layer on top of alerts but isn’t being used directly for detection or alerting. No customer information is shared from Google to VirusTotal.

### Getting started

- **Admins:** Visit the Help Center to learn more about [using VirusTotal reports in the Alert Center](https://support.google.com/a/answer/10502377) and [assigning admin privileges](https://support.google.com/a/answer/9176596).
- **End users:** There is no end user impact.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177):  Gradual rollout (up to 15 days for feature visibility) starting on May 11, 2022

### Availability

- Available to Google Workspace Business Plus, Enterprise Standard, Enterprise Plus, Education Fundamentals and Education Plus customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Enterprise Essentials, Frontline, and Nonprofits, as well as G Suite Basic and Business customers
