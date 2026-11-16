# Admin features for space management via the Chat API are now generally available

Source: https://workspaceupdates.googleblog.com/2024/09/google-chat-api-space-management-functionality-generally-available.html

### What’s changing

Earlier this year, we [introduced](https://workspaceupdates.googleblog.com/2024/05/google-chat-api-space-management-functionality.html) a series of space management capabilities for Workspace admins in the Google Chat API via the Google Workspace Developer Preview Program. These API features are now generally available for all Google Workspace customers and developers.

Using these features, admins can easily perform a variety of space management related tasks at scale. This includes membership management, like adding and removing members, onboarding and offboarding users from spaces, cleaning up inactive spaces, and more.

These features are also available when using the [Google Apps Manager (GAM)](https://github.com/GAM-team/GAM?tab=readme-ov-file), an open source command-line tool that helps administrators to perform bulk operations associated with various aspects of their Google Workspace. The tool can be used to automate space management tasks with command-line scripts, helping to reduce admin overhead and potential errors when using APIs. See this article in our Help Center for more information on [using a third-party tool for mass provisioning](https://support.google.com/a/answer/10014088?hl=en&sjid=16222505011701323095-NC).

### Who’s impacted

Admins and developers

### Why you’d use it

[Space Management tool](https://support.google.com/a/answer/13369245), which allowed admins to view all the spaces within their organization, understand the activity within those spaces, and perform essential actions like deleting a space or assigning space managers. While finding the tool helpful to perform one-off tasks, admins expressed a desire for tools to perform these tasks at scale, for example, with the help of APIs. Admins can now use the Chat API to find information and manage spaces in their organization in bulk or programmatically. Specifically they can:

- **Find and delete inactive spaces:** Using [spaces.search](https://developers.google.com/workspace/chat/api/reference/rest/v1/spaces/search), you can find spaces that haven’t been used since a specified date and time and then delete them.
- **Onboard and offboard users:** Automatically add new users to relevant spaces and remove them from spaces when they leave or change roles.
- **Audit external members:** Monitor and control access to your organization's data by identifying and removing external members from sensitive conversations.
- **Lookup and update space details:** Easily manage space information like names, descriptions, and guidelines.
- **Verify user membership and upgrade roles:** Manage user access and roles within spaces.
- **And more** — please refer to our [developer guidance](https://developers.google.com/workspace/chat/admin-overview#use-the-api) for even more information.

### Getting started

- **Admins and developers:** Use our Developer Documentation to learn how to [authenticate and authorize using administrator privilege](https://developers.google.com/workspace/chat/authenticate-authorize-chat-user#admin-privileges), [managing Google Chat spaces as a Workspace admin](https://developers.google.com/workspace/chat/admin-overview), and [searching for and managing Google Chat spaces for your Google Workspace organization](https://developers.google.com/workspace/chat/search-manage-admin).
- **End users:** There is no end user impact or action required.

### Rollout pace

- Available now

### Availability

- Available for all Google Workspace customers
