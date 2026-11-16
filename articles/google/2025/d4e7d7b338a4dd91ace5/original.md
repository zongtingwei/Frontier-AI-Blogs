# Better understand app access with the new Access Evaluation log event

Source: https://workspaceupdates.googleblog.com/2025/01/access-evaluation-log-event.html

### What’s changing

We’re introducing a new log event, Access Evaluation, which will help admins better understand how security policies affect their users' access to OAuth apps. This includes settings and policies such as [API controls](https://support-content-draft.corp.google.com/a/answer/7281227), [endpoint management configurations](https://support.google.com/a/answer/1734200), [domain wide delegation](https://support.google.com/a/answer/162106?sjid=6586183761865837549-NC) and more. The log contains information on the specific policies applied, when access was granted and the reasoning. Admins can use this information to review their security policies and revise them as needed to protect the sharing of Workspace data with users' apps.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgznTy8910RAIWQ3T7KVGticGf9PSt6dMy6qVlHjDjtiF5v6qVPQWdJuYwEZNmbqZJgu9F58bhOh4WXvnvcTVHRY-iyWXPxcxVVeqT4TKS-8nMkeTBthjRrk79jvgAnlVuREhfz_DF0-IY0hhDWxTU1Ww_M7G5ugrsdKjDLC_uIkX-M_ERjVYdrvZPztbI/s16000/unnamed%20(13).png>)

*Example of an Access Evaluation log*

### Getting started

- **Admins:** Access Evaluation are available in the [audit and investigation tool](https://support.google.com/a/answer/9725452) (*Menu > Reporting > Audit and investigation > Access Evaluation log events*), and the [security investigation tool](https://support.google.com/a/answer/7575955) (*Menu > Security > Security center > Investigation tool > Data source > Access Evaluation log events*)  for specific Google Workspace editions. Visit the Help Center to learn more about Access Evaluation log events.
- **End users:** There is no end user impact or action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on January 30, 2025

### Availability

- Available in the **audit and investigation tool** for all Google Workspace customers.
- Available in the **security investigation tool** for Google Workspace:
- **Frontline** Standard
- **Enterprise** Standard and Plus
- **Education** Standard and Plus
- **Enterprise Essentials** Plus
- **Cloud Identity Premium**
