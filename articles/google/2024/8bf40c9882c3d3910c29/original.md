# Adding audit logs for Gemini for Google Workspace activity 

Source: https://workspaceupdates.googleblog.com/2024/06/adding-audit-logs-for-gemini-for-google-workspace-activity.html

### What’s changing

In addition to the recent announcement of [audit logs for API-based actions](http://workspaceupdates.googleblog.com/2024/05/audit-logs-for-API-based-actions.html), we’re introducing the ability for admins to see new audit logs in Google Drive for activity triggered by Gemini for Google Workspace.

For example, if Gemini for Google Workspace accesses data from a set of files in response to a user query, an ‘item content accessed’ event is generated for each of the accessed files in the [Drive log events.](https://support.google.com/a/answer/4579696)

### Who’s impacted

Admins

### Why it matters

These new audit logs offer admins greater transparency into how Gemini for Google Workspace and [Gemini apps](https://support.google.com/gemini/answer/13594961?visit_id=638531142366165658-985540063&p=privacy_help&rd=1#gemini_apps&zippy=%2Cwhat-are-gemini-apps) leverage your content from Drive, providing granular visibility for security and compliance.

Gemini leverages the content of your Drive to provide more personalized responses based on your prompts. These logs focus on instances where Gemini specifically accesses Drive files on behalf of users to fulfill their requests.

### Getting started

- **Admins:** This feature will be ON by default. No action is required as relevant events will appear in the logs automatically. Visit the Help Center to [learn more about Drive audit logs](https://support.google.com/a/answer/4579696) and [accessing Gemini for Google Workspace.](https://support.google.com/a/answer/14130944?hl=en&co=DASHER._Family%3DBusiness-Enterprise) 
- **Note:** Your ability to run a search depends on your [Google Workspace edition](https://support.google.com/a/answer/6043385?co=DASHER._Family=Enterprise), your [administrative privileges](https://support.google.com/a/answer/1219251), and the [data source](https://support.google.com/a/answer/11482175). You can run a search on all users, regardless of their Google Workspace edition.
- **End users:** No end user impact.

### Rollout pace

- This feature is now available.

### Availability

Available for Google Workspace:

- **Gemini** Business, Enterprise, Education, Education Premium
