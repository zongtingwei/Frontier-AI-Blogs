# Updates to Gmail log events   

Source: https://workspaceupdates.googleblog.com/2025/09/updates-to-gmail-log-events.html

### What’s changing

To support more granular incident investigations and to expand access to this critical security data, we’ve made a few changes to the Gmail Audit Logs.

**1. Addition of the Gmail log events to the audit and investigation tool**

[Gmail log events](https://support.google.com/a/answer/11479100?hl=en), previously only available to customers with access to the Security investigation tool (

*Security > Security center > Investigation tool*), will now also be available to customers with access to the

[audit and investigation tool](https://support.google.com/a/answer/9725452?sjid=9828874156087595948-NA)(

*Reporting > Audit and investigation*) when Gmail is enabled as an application. This is change is now available.

**2. Addition of the Gmail log events to the AdminSDK Reports API**

[Gmail log events](https://support.google.com/a/answer/11479100?hl=en)are now available in the Google Workspace

[Admin SDK Reports API](https://developers.google.com/workspace/admin/reports/v1/appendix/activity/gmail), providing programmatic access to this data.

**3. Gemini Data Access Logging for Gmail log events**

Addressing customer feedback for more granularity in reporting on how Gemini accesses data, a “message content accessed” log event will now be triggered when the Gemini app or Gemini for Workspace apps access Gmail messages on behalf of a user. Those events will have a client type of “API” and an actor application name of “Gemini or Gemini for Workspace”. These events will become available to customers gradually over the next few weeks.

### Who’s impacted

Admins

### Why it matters

Granular audit logs are critical to helping organizations investigate cybersecurity incidents and understand their data usage. The changes announced today expand access to this critical data and expand the depth of analysis that can be performed.

### Rollout pace

- Gradual rollout - please see launch timing notes for each change listed above.

### Getting started

- **Admins**:  As the changes become available, you can get started with your analysis in either the [Audit and Investigation tool](https://support.google.com/a/answer/9725452?hl=en&src=supportwidget0&authuser=0) or the [Admin SDK (Reports API)](https://developers.google.com/workspace/admin/reports/v1/appendix/activity/gmail).
- **End users:** There is no end user setting for this feature.

### Availability

- Available for Google Workspace with audit log eligible licenses. To learn more about the audit log availability for your license types, please review [this Help Center article](https://support.google.com/a/answer/6043385?co=DASHER._Family=Enterprise&sjid=3517810765902325463-NA#log-events).
