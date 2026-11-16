# Google Workspace Updates Weekly Recap - February 7, 2025

Source: https://workspaceupdates.googleblog.com/2025/02/release-notes-02-07-2025.html

### 3 New updates

### *Unless otherwise indicated, the features below are available to all Google Workspace customers, and are fully launched or in the process of rolling out. Rollouts should take no more than 15 business days to complete if launching to both [Rapid and Scheduled Release at the same time](https://support.google.com/a/answer/172177). If not, each stage of rollout should take no more than 15 business days to complete.*

**Insert responses from Gemini directly into email drafts in the Gmail app**

Last year, we introduced the ability for users to ask Gemini questions about their inbox or do things like find specific details in their emails, show unread messages, and more through Gmail Q&A on [iOS](https://workspaceupdates.googleblog.com/2024/10/gmail-q-and-a-now-available-on-ios-devices.html) and [Android](http://workspaceupdates.googleblog.com/2024/08/gmail-q-new-way-of-searching-your-inbox.html) devices. To build upon this, users can now quickly insert responses or content received after asking Gemini a question directly into an email draft. To do so, *open Gemini in the Gmail app (via the Gemini spark at the top right or from a “summarize this email” chip) > ask Gemini a question about the email or your inbox > insert the response by tapping the insert arrow on Android or “Insert” button on iOS.* | Rollout to [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177) is complete. | Available to Google Workspace [Business and Enterprise user](https://support.google.com/a/answer/15756885?hl=en#zippy=%2Cdetailed-list-of-google-ai-features)s with access to Gemini in Gmail. | Visit the Help Center to learn more about [Gemini in Gmail.](https://support.google.com/mail/answer/14355636?hl=en)

![Insert responses from Gemini directly into email drafts in the Gmail app](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhCiVIRMJEp72LPv2VGa-mC2vsp_Iky3atcFAAwWbRIqg-YruhNfk_5AZ1xnCc06Sg2fhrVJwR8k2IdYlicoSNUV8QLAirQd9ao_chdUX-oQg6VgiurbQdaIuIwr-OZzM6v8op7TU_nKlG4_8LasjP9OKdYXRvHCn7xFgyLCR6IXmsVmlSFl8DyxFBUUsY/w301-h640/Insert%20responses%20from%20Gemini%20directly%20into%20email%20drafts%20in%20the%20Gmail%20app.png)

**Improving Google Chat app commands**

Currently, you can [use slash commands in Google Chat messages](https://support.google.com/chat/answer/7655820?hl=en&co=GENIE.Platform%3DDesktop) to communicate quickly with apps. To simplify this process, we’re excited to introduce quick commands, a way for users to invoke an app command directly without typing a slash command. Developers should use [this resource](https://developers.google.com/workspace/chat/quick-commands) to learn how to set up and respond to quick commands for their Google Chat app. When users invoke a quick command, your Chat app receives an APP\_COMMAND interaction event, instead of the MESSAGE interaction event that is sent for slash commands. To modify an existing slash command into a quick command, please follow [these steps](https://developers.google.com/workspace/chat/quick-commands#turn_existing_slash_commands_to_quick_commands). After a developer configures quick commands through the [Chat API configuration page](https://developers.google.com/workspace/chat/configure-chat-api), users can access them by clicking the plus button menu next to the Chat compose box and then selecting their desired quick command. | Rolling out now to [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177) at an extended pace (potentially longer than 15 days for feature visibility), with expected completion by March 3, 2025. | The ability to configure app commands is available to all Google Workspace customers. | The ability to use app commands is available to all Google Workspace customers, Workspace Individual Subscribers, and users with personal Google accounts. | Visit this developer documentation to learn more about [quick commands for Chat apps.](https://developers.google.com/workspace/chat/quick-commands)

![adding quick commands to google chat apps](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi3wSNUook5Pq_d44vvSh2CHiL3NvfcPnhs1LaEIgkyiZC7DkYliG0ny4kX5AbKsMt7ghdNo18-WFzWmN61XKo-SE17wekuJFuX1oOQNtU8Ew8T-mvBYZW6KDG7W47Ni4ct6zbfJk_TJXVHoq5LcEtWdXcKUkKtIsuCM3MPhrxHVmbj6rVIAPmiogwiSx8/w640-h532/Improving%20Google%20Chat%20app%20commands%20%20%20%20%20.png)

**The ability to generate images with people powered by Imagen 3 is now available across Workspace**

We recently upgraded our AI image generation in Workspace to the latest version of [Imagen 3](https://deepmind.google/technologies/imagen-3/), delivering richer details and textures to help bring your creative vision to life. Today, we’re excited to announce that you can now use this technology as you generate images of people in:

- Gemini in the side panel of Google Docs, Sheets, Drive, Slides and Gmail
- [Help me create in Google Docs](https://support.google.com/docs/answer/15559738?hl=en), [Help me visualize in Slides](https://support.google.com/docs/answer/13951829?hl=en), and [Help me create in Vids](https://support.google.com/docs/answer/15001094?hl=en)

Rollout for generating images with people using Gemini in the side panel of Docs, Sheets, Drive, Slides, Gmail, and Vids is complete (in English only). | Available to Google Workspace [Business and Enterprise](https://support.google.com/a/answer/15756885?hl=en#zippy=%2Cdetailed-list-of-google-ai-features) users with access to Gemini. | Visit the Help Center to learn more about [the best of Google AI is now included in Google Workspace subscriptions](https://support.google.com/a/answer/15756885?hl=en#zippy=%2Cdetailed-list-of-google-ai-features).

### Previous announcements

*The announcements below were published on the Workspace Updates blog earlier this week. Please refer to the original blog posts for complete details.*


**Now generally available: improved syncing experience between Google Calendar and third-party calendars**

In June of 2024, we introduced an improved email notification experience between Google Calendar and third-party calendar services, like Outlook, via beta. Beginning this week, this update is now generally available. | Learn more about [improved syncing between Google Calendar and third-party calendars.](http://workspaceupdates.googleblog.com/2025/02/improved-syncing-experience-between-google-calendar-and-3p-calendars-now-generally-available.html) 

**Additional improvements to everyday actions in Google Sheets**

This week, we announced additional improvements available for everyday actions in Sheets: 1) pasting data is now up to 50% faster when you’re pasting from one spreadsheet to another, 2) filter conditions can now be set up to 50% faster than before, and 3) spreadsheets now load existing data up to 30% faster. | Learn more about [Sheets improvements.](http://workspaceupdates.googleblog.com/2025/02/improvements-to-everyday-google-sheets-actions.html) 

**Google Meet adds more screen reader options for in-meeting reactions**

To improve access for users with vision disabilities, we are adding several more options for how reactions in Google Meet are experienced through screen readers. You can access and adjust the settings at any time during the meeting by *pressing Shift+R or from the Settings menu (Three-dot overflow button > Settings > Reactions > Accessibility).* | Learn more about [screen reader options.](http://workspaceupdates.googleblog.com/2025/02/more-screen-reader-options-for-in-meeting-reactions-google-meet.html) 

**Developers can now add form field validation to Google Workspace add-ons and Google Chat app cards**

Workspace add-ons and Chat app developers can add client-side input validation to Chat apps and add-ons. | Learn more about [adding form field validation to add-ons and app cards.](http://workspaceupdates.googleblog.com/2025/02/add-form-field-validation-to-add-ons-and-chat-apps.html) 


**Know who an event is shared with when using shared Google Calendars**

Users with the ability to “Make changes to events” can now see the members of the shared calendar, i.e. who their events are shared with. | Learn more about [using shared Google Calendars.](http://workspaceupdates.googleblog.com/2025/02/know-who-event-is-shared-with-when-using-shared-google-calendars.html) 

**Now generally available: Easily migrate files from Microsoft OneDrive to Google Drive**

In October 2024, we expanded our data migration services to include the ability for Admins to transfer OneDrive data to Google Drive. This functionality is now generally available. You can migrate the files of up to 100 users at a time, including the files corresponding access permissions with shared members. | Learn more about [migrating files.](http://workspaceupdates.googleblog.com/2025/02/migrate-files-from-microsoft-one-drive-to-google-drive-general-availability.html)

**NotebookLM and NotebookLM Plus now available as a Google Workspace core service with enterprise-grade data protection**

NotebookLM and NotebookLM Plus, previously introduced as additional services, are now included as core services for Workspace Business and Enterprise customers. Covered under your Google Workspace terms of service, these apps offer the same enterprise-grade data protections and level of technical support as other Workspace core services. | Learn more about [NotebookLM and NotebookLM Plus.](http://workspaceupdates.googleblog.com/2025/02/notebooklm-and-notebooklm-plus-now-workspace-core-service.html)

**Easily convert data to people chips and update chip format in Google Sheets**

Similar to the functionality in Google Sheets that helps you easily convert data to dropdown chips, you can now use bulk chip conversion for people chips. | Learn more about [chips in Sheets](http://workspaceupdates.googleblog.com/2025/02/convert-data-to-people-chips-in-google-sheets.html).

**Google Vault now supports the Gemini app**

Google Vault now supports the Gemini app (on web and mobile). Going forward, admins can use Vault for eDiscovery tasks to search Gemini app conversations and create an export of your search results. | Learn more about [Vault supporting the Gemini app.](http://workspaceupdates.googleblog.com/2025/02/google-vault-now-supports-gemini.html)

### Completed rollouts

### *The features below completed their rollouts to [Rapid Release domains, Scheduled Release domains](https://support.google.com/a/answer/172177), or both. Please refer to the original blog posts for additional details.*

**Rapid Release Domains:**

**Scheduled Release Domains:**

**Rapid and Scheduled Release Domains:**


*For a recap of announcements in the past six months, check out*

[What’s new in Google Workspace (recent releases](https://support.google.com/a/table/7314896)

*).*
