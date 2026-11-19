# Starter prompts and descriptions for Google Chat apps and agents

Source: https://workspaceupdates.googleblog.com/2026/11/starter-prompts-and-descriptions-for-Google-Chat-apps-and-agents.html

Developers can now add starter prompts and descriptions to their Google Chat apps, helping users understand what an app or AI agent can do from their very first conversation. When a user opens a direct message with a Chat app, they’ll see the app’s description and up to three suggested prompts to help them get started. Both features can be set up in the Google Cloud console without writing any code.

Developers can choose between two types of starter prompts:

- **Text prompts:** Clicking the prompt sends the message to the app or agent.
- **Command prompts:** Clicking the prompt runs one of the app's existing slash commands or quick commands.

Prompts can also be localized, so users see them in their preferred language.

App descriptions give users context about what an app does, who it’s for, and how to use it. For example, an IT help desk agent could describe the types of requests it handles and offer starter prompts like “Reset my password” or “Check ticket status.”

Starter prompts and app descriptions also work with agent sessions, which are now in developer preview. For agents with sessions turned on, users see the app’s description and starter prompts on the sessions home page when they start a new conversation. Visit the developer documentation to [learn more about organizing conversations into sessions](https://developers.google.com/workspace/chat/sessions).

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjAsArXP-pXy4XHz9gLAcFW-PwMuOLZ4UmlUOJG-OHMDMSWLwimmqVKMU-N255m905FX_vilmmo0rbKCWyRQ91pgcMcqyhq0co4_lQb3GmJup8yrKkOPXv93kAWB9cZMo0yGVl6if0613DlLdlFkiDij35gl3JcgnyA7SqZC-R_H39mm45cyQygahwmXYk/s1600/Starter%20prompts%20and%20descriptions%20for%20Google%20Chat%20apps%20and%20agents%20-%207190.png) | 
| *Starter prompts and an app description appear when a user opens a direct message with a Google Chat app.* | 

### Getting started

- **Admins:** There is no admin control for this feature.
- **End users:** There is no end-user setting for this feature. Starter prompts and app descriptions appear in Chat apps whose developers have set them up.
- **Developers:** Starter prompts and app descriptions can be configured on the Chat API configuration page in the Google Cloud console. Visit the Google Chat API documentation to [learn more about configuring starter prompts](https://developers.google.com/workspace/chat/receive-respond-interactions#starter-prompts).

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Full rollout (1–3 days for feature visibility) starting on November 16, 2026

### Availability

- Available to all Google Workspace customers and Workspace Individual subscribers

### Resources

- Google Chat API Developers: [Configure starter prompts](https://developers.google.com/workspace/chat/receive-respond-interactions#starter-prompts)
- Google Chat API Developers: [Organize conversations into sessions](https://developers.google.com/workspace/chat/sessions)
