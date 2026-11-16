# Access Gemini Audit logs using the Reporting API, the security and audit investigation tools

Source: https://workspaceupdates.googleblog.com/2025/07/gemini-audit-logs-reporting-api-audit-and-security-invesitgation-tools.html

### What’s changing

Gemini Audit logs are now accessible through the [Reporting API (Admin SDK)](https://developers.google.com/workspace/admin/reports/v1/get-start/overview). This allows admins to track user activity and interactions with Gemini in the Gemini app and Workspace apps, including:

- The **action** performed by the user within a Workspace application, initiated or assisted by Gemini. For example: formalizing copy, generating a background, or summarizing a conversation.
- The **specific app** where Gemini was used, for example Chat, Gmail, or Docs.
- The **specific features** which were used, for example “help me write”, “remove image background” or “help me organize”.
- And more – see our API documentation for more information on the [types of Gemini in Workspace activity you can query](https://developers.google.com/workspace/admin/reports/v1/appendix/activity/gemini-for-workspace).

As part of this update, this information will be available in the [security investigation tool](https://support.google.com/a/answer/7575955) and [audit investigation tool](https://support.google.com/a/answer/9725452) as well.

### Who’s impacted

Admins

### Why you’d use it

Admins can use the Reports API to analyze how their users are engaging with Gemini at scale. These valuable insights can help organizations get the most out of Gemini. Specifically:

- **Monitoring adoption and usage:** Admins can track the overall use of Gemini features across the organization and within specific Workspace applications (Gmail, Docs, Slides, Sheets, Gemini app). This includes identifying the number of active Gemini users, their usage patterns per app, and the “Last Used” time stamp for each user.
- **Understanding feature utilization:** The reports detail how frequently specific Gemini features like content summarization and generation are used within different applications.
- **Identifying training needs:** By observing feature and app usage, admins can pinpoint areas where users might require additional training or resources to maximize their use of Gemini's capabilities.
- I**dentifying power users:** The reports can help identify individuals who are heavily utilizing Gemini features, potentially recognizing internal champions who can share their expertise and best practices with other users.

Further, surfacing this information in the audit and investigation tool can help admins review user activity related to Gemini, while the security and investigation tool can help admins to identify, triage, and take action on potential security and privacy issues.

### Getting started

- **Admins:** Use our API documentation for more information on [auditing Gemini in Workspace Apps events](https://developers.google.com/workspace/admin/reports/v1/appendix/activity/gemini-for-workspace), [the security investigation tool](https://support.google.com/a/answer/7575955), and the [audit investigation tool](https://support.google.com/a/answer/9725452).
- **End users:** There is no end user impact or action required.

### Rollout pace

- **Reports API:** Available now.
- **Security investigation tool and the audit investigation tool**: Extended rollout (potentially longer than 15 days for feature visibility) beginning on July 1, 2025

### Availability

- Available for all customers with a Google Workspace edition that includes access to Gemini in Workspace apps, as well as customers with a Gemini add-on\*.
- The Reports API and audit and investigation tool is available for all Google Workspace customers.
- The security investigation tool is available for Google Workspace
- **Frontline** Standard and Plus
- **Enterprise** Standard and Plus
- **Education** Standard and Plus
- **Enterprise Essentials Plus** 
- **Cloud Identity Premium**

*\*As of January 15, 2025, we’re no longer offering the Gemini Business and Gemini Enterprise add-ons for sale. Please[refer to this announcement for more details](https://workspaceupdates.googleblog.com/2025/01/expanding-google-ai-to-more-of-google-workspace.html).*
