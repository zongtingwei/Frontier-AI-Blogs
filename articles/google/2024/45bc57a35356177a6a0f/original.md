# Google Workspace Updates Weekly Recap -  September 20, 2024

Source: https://workspaceupdates.googleblog.com/2024/09/release-notes-09-20-2024.html

### 3 New updates

### *Unless otherwise indicated, the features below are available to all Google Workspace customers, and are fully launched or in the process of rolling out. Rollouts should take no more than 15 business days to complete if launching to both [Rapid and Scheduled Release at the same time](https://support.google.com/a/answer/172177). If not, each stage of rollout should take no more than 15 business days to complete.*

**Ability to create announcement spaces using the Google Chat API is now generally available**

In June, we introduced the option to [create announcement spaces using the Google Chat API through the Google Workspace Developer Preview Program](https://developers.google.com/workspace/chat/docs/release-notes#June_26_2024). We’re excited to announce Google Workspace developers can now use the Chat API to create announcement spaces, plus read and update the permission settings of a space. | Rolling out now to [Rapid Release domains and Scheduled Release domains](https://support.google.com/a/answer/172177). | Available to all Google Workspace customers. | Visit these Developer Docs for more information: [PredefinedPermissionSettings](https://developers.google.com/workspace/chat/api/reference/rest/v1/spaces#Space.FIELDS.predefined_permission_settings) and [PermissionSettings](https://developers.google.com/workspace/chat/api/reference/rest/v1/spaces#Space.PermissionSettings) fields.

**Additional improvements to tables in Google Sheets**

Following [our announcement of improvements](http://workspaceupdates.googleblog.com/2024/08/release-notes-08022024.html) to tables in Google Sheets, we’re adding even more enhancements to the experience. More specifically, you can now:

1\. Insert a blank table from the pre-built table sidebar 

![Insert a blank table from the pre-built table sidebar](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgGeobfY5ZyQEJ5HK12WOMAZv2eeU0LcC0zbVAI1bhAfSeSsFkX6s8XboWpJWfMCXCjaBIHqljq9AAPJJw4nsrf0hdSjieMTWLSFeZ8p9-lenTEnsilyIpanfxk2XN_7j1VQGYv4ezUpKRQu8J5HS8kS6TyXN9u-lslMT7Kf84w73JzOEUVDsjtUIU3fuk/s16000/Insert%20a%20blank%20table%20from%20the%20pre-built%20table%20sidebar.png)


2. Reference tables successfully via IMPORTRANGE. For example, if you had a table named Table1 with column header values of of Column 1, Column 2, Column 3, etc.: 

  - To import the table range, including header cells, you would input: =IMPORTRANGE(spreadsheet\_url, “Table1\[#ALL\]”) 
  - To import the table range, excluding header cells, you would input: =IMPORTRANGE(spreadsheet\_url, “Table1\[#DATA\]”) 


3. Use the following keyboard shortcuts to easily convert ranges to tables:

- Cmd+Opt+T for Mac
- Ctrl+Alt+T for Linux and Windows
- Ctrl+Alt+Shift+T for Chrome OS

Rollout to

[Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177)for #1 is complete. | Rolling out to

[Rapid Release domains](https://support.google.com/a/answer/172177)now for #2 and #3; launch to

[Scheduled Release domains](https://support.google.com/a/answer/172177)planned for September 26, 2024 for #3 and October 3, 2024 for #2. | Available to all Google Workspace customers, Workspace Individual Subscribers, and users with personal Google accounts. | Visit the Help Center to learn more about

[using tables in Google Sheets](https://support.google.com/docs/answer/14239833?hl=en)and

[convert range to table shortcuts](https://support.google.com/docs/answer/181110?hl=en&co=GENIE.Platform%3DDesktop#zippy=%2Cchrome-os-shortcuts%2Cmac-shortcuts%2Cpc-shortcuts).

**Introducing Dual Screen on Meet**

Following [the recent announcement](http://workspaceupdates.googleblog.com/2024/09/release-notes-09-06-24.html) of an improved user experience for Google Meet on Android devices, we’re excited to introduce an additional feature, available on the [Pixel 9 Pro Fold device](https://www.google.com/aclk?sa=l&ai=DChcSEwiMhqyj8riIAxXoaEcBHYisF0cYABAZGgJxdQ&co=1&ase=2&gclid=CjwKCAjw3P-2BhAEEiwA3yPhwA27Po-kWTkIoUMONQHbWHbA7YJnfh2xIUzkQjqo0ffT9dvsBlxUghoCKLQQAvD_BwE&sig=AOD64_3rhnB46rEVrjczOEnlBG-xg4bXUw&q&nis=4&adurl&ved=2ahUKEwjgoKSj8riIAxXkEGIAHfCkPSMQ0Qx6BAgNEAM), that provides you with a more immersive video call experience. Through the use of the front and inner cameras, you can now show both yourself and what you're looking at at the same time. Additionally, the person you're video chatting with can be seen on both the inner and outer screens to include everyone around you in the call. | Rollout to [Rapid Release domains](https://support.google.com/a/answer/172177) is complete; rolling out now to [Scheduled Release domains](https://support.google.com/a/answer/172177). | Available to all Google Workspace customers, Workspace Individual Subscribers, and users with personal Google accounts. | Visit the Help Center to learn how [Dual Screen on Google Meet works.](https://support.google.com/meet/answer/15454341)

![Use both screens during a Meet call - rear screen view of foldable](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhCQtbC3wfVU__M9rNdbZGv1wWc_VdCUfZ4zW_CDH3UrL1NO0a7iTlfclHsbM-Dl8OP0p31YEXmhIOC2h-y2V-dJ8vgHrn6Y-cS_2TLCXIgO1dmmHozE7K14OGku6tzehNqLYQ7k6dbtprZWn8o2I_w1_2TPfpznZm_VBgVpwIHdWXhIIt04kS7Hc7asDk/w179-h400/Use%20both%20screens%20during%20a%20Meet%20call%20-%20rear%20screen%20view%20of%20foldable.png)

*Use both screens during a Meet call - rear screen view of foldable*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhfPB0s17GEeO7MEXLO8yVLwPJEAVcizRMMNx5NBt4qYlq8JKM6Xn8QmLRNq9R3LKBwnb1ni2Qgyj0zLDt95SKmkqMwO4Djj1wjT-VrVBG_U8TKMtuhdXwvyL0hoPCzpRCz-NyqhLyayc_0lPK-N8dsC_UvzUYztmm7-RVMvcvi3Lw_lgkvIJVdcE2ashw/w309-h320/Use%20both%20screens%20during%20a%20Meet%20call%20-%20front%20screen%20view%20of%20foldable.png)

*Use both screens during a Meet call - front screen view of foldable*

### Previous announcements

*The announcements below were published on the Workspace Updates blog earlier this week. Please refer to the original blog posts for complete details.*


**Adding multi-monitor support to Google Slides**

We’re making it easier to view your Google Slides presentation controls on your computer while presenting to an audience using a connected external monitor or projector. | Learn more about [multi-monitor support in Slides.](http://workspaceupdates.googleblog.com/2024/09/adding-multi-monitor-support-to-google-slides.html) 

**New beta available that restricts access to folders in Google Drive**

We’ve introduced a beta that allows shared drive managers to restrict folders to specific users within a shared drive. This provides shared drive managers with greater flexibility to keep relevant content within a single shared drive, while restricting access to shared folders with sensitive information. | Learn more about [restricting folder access.](http://workspaceupdates.googleblog.com/2024/09/google-drive-beta-to-restrict-folder-access.html)

**New design and accessibility improvements for embedded Google Calendars**

Starting this week, you’ll notice a refreshed look and feel for embedded calendars that is in line with Google Material Design 3 and now includes enhanced accessibility features, such as the ability to use an embedded calendar with a screen reader and keyboard shortcuts to navigate more easily, and more. | Learn more about [embedded Google Calendars](http://workspaceupdates.googleblog.com/2024/09/update-look-and-feel-embedded-google-calendars.html).

**NotebookLM now available as an Additional Service**

Last year, we introduced an Early Access App called NotebookLM, an experimental product using some of Google's most advanced models, like Gemini 1.5 Pro, that helps you gain critical insights grounded in the content of source documents you trust. We’re excited to announce that NotebookLM is officially available as an Additional Service. | Learn more about [NotebookLM](http://workspaceupdates.googleblog.com/2024/09/notebooklm-now-available-as-additional-service.html).

**Admin features for space management via the Chat API are now generally available**

Earlier this year, we introduced a series of space management capabilities for Workspace admins in the Google Chat API via the Google Workspace Developer Preview Program. These API features are now generally available for all Google Workspace customers and developers. | Learn more about [space management via the Chat API.](http://workspaceupdates.googleblog.com/2024/09/google-chat-api-space-management-functionality-generally-available.html) 

**Create birthdays in Google Calendar**

To ensure a birthday is never missed, we’re introducing the ability to create and modify birthday events in Google Calendar on Android devices. | Learn more about [birthdays in Calendar.](http://workspaceupdates.googleblog.com/2024/09/create-birthdays-in-google-calendar.html) 

**Additional iOS data exfiltration enhancement: account level data sharing between Google Workspace apps and non-Google Workspace apps on or off**

Admins can now enable content sharing on personal Workspace accounts while preventing data sharing from corporate Workspace accounts on iOS devices. | Learn more about [iOS data exfiltration enhancements.](http://workspaceupdates.googleblog.com/2024/09/additional-ios-data-exfiltration-enhancements.html)

### Completed rollouts

### *The features below completed their rollouts to [Rapid Release domains, Scheduled Release domains](https://support.google.com/a/answer/172177), or both. Please refer to the original blog posts for additional details.*

**Rapid Release Domains:**

**Rapid and Scheduled Release Domains:**

*For a recap of announcements in the past six months, check out[What’s new in Google Workspace (recent releases](https://support.google.com/a/table/7314896)).*
