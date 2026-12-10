# View Gemini Notebook usage metrics in the Gemini reports dashboard in the Admin console

Source: https://workspaceupdates.googleblog.com/2026/12/view-gemini-notebook-usage-metrics-in-the-Gemini-reports-dashboard-in-the-Admin-console.html

Google Workspace administrators can now access usage metrics for Gemini Notebook in the [Gemini reports dashboard](https://knowledge.workspace.google.com/admin/generative-ai/review-gemini-usage-in-your-organization#usage) in the Admin console, providing greater insights into how Gemini Notebook is adopted and used across their organizations. Building on [audit logs for Gemini Notebook](https://workspaceupdates.googleblog.com/2026/08/introducing-comprehensive-audit-logs-for-Gemini-Notebook-in-the-Workspace-Admin-console.html), this update introduces visibility into Gemini Notebook usage at both the organization level and the individual user level.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi__yGGHLOkAIV3OLJ5IIlM7Evm-cTp9qqtDGQ6I2SxfRVi4pg60MTEhG3RK6X6L-eymTMqLsGK7av3E5lK3bWGx3Dfv8kypEd8UP_gS5ujSLVx1TuhM7McHN1JM8QBTO5ZAd-H8CZCDsZSnk2WEx5gylFxYsX6ioirITNqpOt0JipdEqFX0WzXNmS4UO0/s1600/View%20Gemini%20Notebook%20usage%20metrics%20in%20the%20Gemini%20reports%20dashboard%20in%20the%20Admin%20console%20-%206844.png) | 
| *Gemini Notebook usage metrics in the ‘Org-level usage’ section of Gemini reports in the Admin console*   | 

**Additional details**

Within Gemini reports, administrators can review Gemini Notebook activity across two views:

- **Org-level usage:** In the “Gemini usage per interaction” table, view how many times and by how many unique users content was summarized or generated in Gemini Notebook, filtered by date range, organizational unit (OU), or group.
- **User-level usage:** In the “Gemini app usage by user” table, view individual Gemini Notebook adoption levels alongside other Workspace apps—and export table or raw data—to identify high-adoption teams or users who could benefit from onboarding and training resources.

For programmatic analysis, administrators can also query Gemini Notebook utilization events using the [Admin SDK Reports](https://developers.google.com/workspace/admin/reports/v1/appendix/activity/gemini-in-workspace-apps) API (under gemini\_in\_workspace\_apps) or BigQuery log exports. Logged actions include:

- classic\_use\_case\_notebooklm\_generate\_chat\_response: Generates a conversational response to a user’s query.
- classic\_use\_case\_notebooklm\_generate\_source\_guide: Generates a source guide for a specific uploaded source when selected by the user.
- classic\_use\_case\_notebooklm\_generate\_studio\_artifact: Generates a Studio artifact based on the user’s sources when initiated by the user.
- classic\_use\_case\_notebooklm\_perform\_source\_discovery: Discovers potential source options based on user-inputted discovery parameters.
- classic\_use\_case\_notebooklm\_generate\_notebook\_guide: Generates a notebook guide based on the user’s uploaded sources (logged as proactive background activity and not counted toward active usage totals).

### Getting started

- **Admins:** Gemini Notebook usage metrics are available by default in the Admin console under Generative AI > Gemini reports > Org-level usage and User-level usage. Visit the Help Center to [learn more about reviewing Gemini usage in your organization](https://knowledge.workspace.google.com/admin/generative-ai/review-gemini-usage-in-your-organization#usage) and [Gemini for Google Workspace log events](https://knowledge.workspace.google.com/admin/reports/gemini-for-workspace-log-events).
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available now

### Availability

- Available to all Google Workspace customers that have access to [Gemini reports](https://knowledge.workspace.google.com/admin/generative-ai/review-gemini-usage-in-your-organization) in the Admin console

### Resources

- Google Workspace Admin Help: [Review Gemini usage in your organization](https://knowledge.workspace.google.com/admin/generative-ai/review-gemini-usage-in-your-organization#usage)
- Google Workspace Admin Help: [Gemini for Google Workspace log events](https://knowledge.workspace.google.com/admin/reports/gemini-for-workspace-log-events)
- Google Workspace Admin SDK Reports API: [Gemini in Workspace Apps Activity Events](https://developers.google.com/workspace/admin/reports/v1/appendix/activity/gemini-in-workspace-apps)
- Google Workspace Updates Blog: [Introducing comprehensive audit logs for Gemini Notebook in the Workspace Admin console](https://workspaceupdates.googleblog.com/2026/08/introducing-comprehensive-audit-logs-for-Gemini-Notebook-in-the-Workspace-Admin-console.html)
