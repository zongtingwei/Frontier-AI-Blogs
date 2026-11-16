# Effortlessly work with ServiceNow data across Google Chat and Sheets

Source: https://workspaceupdates.googleblog.com/2025/08/servicenow-google-chat-google-sheets.html

### What’s changing

[ServiceNow](https://www.servicenow.com/), a platform that helps unite people, processes, and systems with AI-powered products for all of their workflows, is now integrated with Google Chat and Sheets.

With the ServiceNow and Google Chat integration, users are now able to interact directly with ServiceNow's [Virtual Agent within Google Chat](https://www.servicenow.com/docs/bundle/zurich-conversational-interfaces/page/administer/virtual-agent/concept/gchat-conv-integration.html). They can use natural language to resolve issues, get things done, get fast and automated help and support, and seamlessly transition to a live support agent without ever leaving the chat window. See more: [Conversational Integration with Google Chat app](https://www.servicenow.com/docs/bundle/zurich-conversational-interfaces/page/administer/virtual-agent/concept/gchat-conv-integration.html) in the ServiceNow Store and [ServiceNow Community](https://www.servicenow.com/community/virtual-agent-nlu-articles/google-chat-integration-with-nlu-virtual-agent-available-with/ta-p/3339523).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhrvdoE9KX0D0kH_ksRvvdQtSfH-9LwEyAQ7jzBMRbaJh7a8P2t5hVUN9W9VLTuJ2SiCo5r2I2VkYmrKnsjODYLm4UutZcxoa2rNXTMz6rpCKvpxmexdfWo1EhhyXvh95_sxjUKl2AiZFd0RCvRtN_R2tuCqaGm1iP6KlYZNwjCUeRYckkVnzqCVJxnDpc/s16000/Now%20Virtual%20Agent%20in%20Google%20Chat%20-%20repeating.gif)

With the ServiceNow and Google Sheets integration, users can bypass manual file downloads and uploads and export data from ServiceNow directly into Sheets. In addition to streamlining the data export process, this new functionality enhances data accessibility and enables users to leverage Sheets’ powerful data management and visualization features.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiTK5fX0N5puKSJ0UN4eD5wwcqgokBnjD5-iYOEdU6OveGcTbU6d6TeGJ85eIK0Q5zCp7BPzlQnlPKYmaViruflcz6O1-LaK_XPLjTsEq1CmVmLvZcQtVh6eBpzFeK7GZecfhNl_jenBL-zKaznDYM_lWWqtpmv-5kQZUfmasfJq1vIcBYYyElX1Mveipw/s16000/ServiceNow%20Google%20Sheets%20integration.gif)

### Getting started

**Admins:**

- Google Chat:
- Admins will need to install the integration from the [ServiceNow store](https://store.servicenow.com/store/app/ee41a6ca1b87e654159bc845624bcbe8). See [details here](https://www.servicenow.com/docs/bundle/zurich-conversational-interfaces/page/administer/virtual-agent/concept/gchat-conv-integration.html). Note: To install the integration, customers must be on ServiceNow's Yokohama patch 6 release or later.
- Google Sheets:
- All the configuration steps must be followed by the ServiceNow admin to set up authentication. Visit the [Set up OAuth application on the Google Sheets API](https://www.servicenow.com/docs/bundle/yokohama-platform-administration/page/administer/exporting-data/task/set-up-oauth-app-gsheets-api.html) and [Configure ServiceNow connection and credential aliases for Google Sheets](https://www.servicenow.com/docs/bundle/yokohama-platform-administration/page/administer/exporting-data/task/config-connect-credentials-aliases-for-gsheets.html) resource for more information.

**End users:**

- Google Chat:
- In a new chat, enter [your domain’s app name](https://www.servicenow.com/docs/bundle/yokohama-platform-administration/page/administer/exporting-data/task/config-connect-credentials-aliases-for-gsheets.html) and select it.
- If an automated welcome message displays in the chat window, you are all set to use Google Chat with Virtual Agent.
[Visit the ServiceNow Virtual Agent Documentation for more information](https://www.servicenow.com/docs/bundle/zurich-conversational-interfaces/page/administer/virtual-agent/concept/gchat-conv-integration.html).
- Google Sheets: On the ServiceNow platform:
- Navigate to any list from the All menu.
- In the column menu for the list, click Export > Google Sheets. If you don’t see this option in the list column menu, contact your admin.
- Follow the authentication steps to ensure your Google account access.
- Note: You’ll only need to follow the authentication steps the first time you export to Google Sheets and after your authentication session has timed out (as set by your administrator).
- Visit the ServiceNow Documentation on [Exporting table records to Google Sheets for more information](https://www.servicenow.com/docs/bundle/yokohama-platform-administration/page/administer/exporting-data/concept/setup-gsheet-export.html).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now.

### Availability

- Available to all Google Workspace customers, Workspace Individual Subscribers, and users with personal Google accounts
