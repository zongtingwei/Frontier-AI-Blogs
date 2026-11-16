# Pre-configure the Google Workspace apps admin setting for the Gemini app ahead of general availability

Source: https://workspaceupdates.googleblog.com/2025/04/configure-access-to-google-workspace-apps-in-gemini-ahead-of-general-availability.html

### What’s changing

Workspace apps (formerly known as [Workspace Extensions](https://workspaceupdates.googleblog.com/2024/07/gemini-workspace-extensions-beta.html)) for the Gemini app will soon transition from open beta to general availability. We know that switching between apps to complete tasks can be tedious and time consuming, so with Gemini now able to connect across your apps, like Gmail, Docs, Calendar, and Drive, it can provide more context to your prompts and help you be more productive.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEihlRGyUn4_CEyW3XKjamGA_SrH-gzwZahJ8YhEJzFhHAXolzzs15YgyLsJXGdWd34E-Pk_bwXSfyEg6ltPMyRmPghyfE8OfgFGoSWnTc4nuWOOfJuS6EK6D49USCfnfGmOI6hfx2rtVQLaQ5EcHAsAaRmoBOq-Vmod23i0hAvDFGVeUz3JiLMrcel4RyM/s16000/8TtxTj6vvh3rBEX.png)

*Generative AI > Gemini App > Apps > Allow access to Workspace apps after beta (upcoming general availability)*

As part of this transition, we will turn the Workspace apps admin setting **ON by default**. We expect general availability to begin rolling out by the end of April 2025. **Starting today, admins can decide whether access is ON or OFF when the feature becomes generally available using the new “Allow access to Workspace apps after Beta (upcoming general availability)” setting.**

Providing the admin setting ahead of general availability provides admins time to review their configuration ahead of the launch:

- No action is required if you want Workspace apps to remain “ON” for users with the Gemini app enabled.
- If you do not want your users to access Workspace apps in the Gemini app or have custom settings at the user, group, or organizational unit (OU) levels, please configure the “Allow access to Workspace apps after Beta (upcoming general availability)” setting as soon as possible.

### Additional details

- Workspace apps are only available to users 18+.
- Google Workspace apps honors access control settings for files within Drive, meaning users can only access files that they own or have been shared with them (excluding files shared via Shared Drive).
- Your use of Gemini with Workspace apps is governed by your organization’s Workspace agreement, including the [Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum). Your chats and uploaded files in Gemini app won’t be reviewed by human reviewers or otherwise used to train generative AI models without your permission. [Refer here for more detail](https://support.google.com/a/answer/15706919#zippy=%2Chow-do-the-workspace-extensions-in-the-gemini-app-work).
- The beta setting, “Allow access to Workspace apps in Beta (current phase)”, will be removed from the admin console once the feature becomes generally available.
- Workspace apps are **not available** to [Google Workspace users accessing Gemini as an additional Google service](https://support.google.com/a/answer/14587583?sjid=16820104953708905997-NA).
- This update **does not impact** your current [Gemini app service setting](https://support.google.com/a/answer/14571493).

### Getting started

- **Admins**: Review and update the Workspace apps setting before the general availability expected to begin at the end of April. Visit the Help Center for more information on [turning Workspace apps in Gemini on or off](https://support.google.com/a/answer/15293691).
- **End users:** If enabled by your admin, connecting Google Workspace allows users 18 and older to summarize, get quick answers, and find information from apps and services like Gmail, Docs, and Drive directly in Gemini. Visit the Help Center to learn more about [using Google Workspace apps](https://support.google.com/gemini/answer/14959807).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on April 2, 2025

### Availability

- **Business** Starter, Standard, Plus
- **Enterprise** Starter, Standard, Plus
- **Education** Fundamentals, Standard, and Plus
- **Frontline** Starter and Standard
- **Essentials, Enterprise Essentials, and Enterprise Essentials Plus**
- **Nonprofits**

Available for Google Workspace customers with these add-ons:

- Gemini **Business**\*
- Gemini **Enterprise**\*
- Gemini Education
- Gemini Education Premium

*\*As of January 15, 2025, we’re no longer offering the Gemini Business and Gemini Enterprise add-ons for sale. P[lease refer to this announcement for more details](https://workspaceupdates.googleblog.com/2025/01/expanding-google-ai-to-more-of-google-workspace.html).*

### Resources

- [Google Workspace Admin Help: Turn Workspace extensions in Gemini on or off](https://support.google.com/a/answer/15293691) 
- [Google Workspace Admin Help: Turn Gemini on or off as a core service](https://support.google.com/a/answer/14571493#gemini-extensions)
- [Google Workspace Admin Help: Generative AI in Google Workspace Privacy Hub](https://support.google.com/a/answer/15706919)
- [Google Help: Use extensions in Gemini with a work or school Google Account](https://support.google.com/gemini/answer/14959807)
- [Google Workspace Updates Blog: Google Workspace extensions for Gmail, Google Drive and Google Docs are now available in open beta for Gemini](https://workspaceupdates.googleblog.com/2024/07/gemini-workspace-extensions-beta.html)
- [Google Workspace Updates Blog: Expanding Google Workspace extensions available in open beta for the Gemini app](https://workspaceupdates.googleblog.com/2024/10/gemini-app-extensions-calendar-keep-tasks-beta.html)
