# Manage spaces at scale with new Chat API functionality

Source: https://workspaceupdates.googleblog.com/2024/05/google-chat-api-space-management-functionality.html

### What’s changing

We are pleased to announce the  launch for additional features of Chat API via the [Developer Preview Program](https://developers.google.com/workspace/preview), enabling space management at scale on behalf of admin users. These new features, which you can read more about down below, are available to all users currently enrolled in the Developer Preview Program. See here for more information on [how to enroll in the Developer Preview program](https://developers.google.com/workspace/preview).

### Who’s impacted

Admins and developers

### Why you’d use it

In 2023, we launched the [Space Management tool](https://support.google.com/a/answer/13369245), which allowed admins to view all the spaces within their organization, understand the activity within those spaces, and perform essential  actions like deleting a space or assigning space managers. While finding the tool helpful, admins expressed a desire for more robust tools to perform these tasks faster and at scale, for example, with the help of APIs. Admins can now use the Chat API to find information and manage their spaces in bulk— specifically they’ll be able to:

- **Audit spaces:** Admins can pull a list of all spaces in their organization, which includes detailed information about space settings and metadata like member counts, history setting status, the ability to invite external guests, and more. The list will be exported to a CSV file for further analysis and audit.
- **Delete inactive spaces in bulk:** It’s common to create spaces for projects and initiatives that are only relevant for a specific period of time. As these projects move toward completion, activity in these spaces become inactive or abandoned altogether without deletion. This can result in a huge amount of clutter, making it for end users to navigate and search for relevant spaces, and for admins, making it difficult to audit and take action when managing your spaces. You can now easily detect and delete  all inactive or unused spaces, or create an automated cleanup task with the help of Chat API.

However, there are some cases where less active spaces should not be deleted, such as spaces dedicated to quarterly or annual events. In these situations, admins can use the new API functionality to **identify space managers** so they can reach out and confirm whether a space should be deleted.


- **User onboarding and offboarding:** When a new user joins an organization, it’s important that they’re connected to all relevant spaces, including organization wide spaces or spaces based on specific departments or job roles. Admins can use this functionality to automatically add users to relevant spaces based on specific attributes like their department, role, location, and more.

Conversely, it’s also important to ensure users are removed from spaces when they leave an organization or change roles. Admins can quickly identify all spaces where an outgoing user is a member of and remove them from spaces that are no longer relevant to them.

- **Audit external members:** To monitor and control access to organizations' data, admins can conduct an audit of membership for a specific user or group of users. Admins can use the Google Chat API to generate a list of all space members — this information, combined with a query to the People API, can assist in identifying a space’s external members. As a result, admins may choose to remove specific users from organization's conversations. This can be done on a space-by-space basis using the API directly or with the help of  your own scripts, adjusted to the unique process in your organization.

### Getting started

- **Admins and developers:** 
- If you are part of the Google Workspace Developer Preview, you will get these features by default. Otherwise, you must [apply for access using this form](https://developers.google.com/workspace/preview).
- Use our Developer Documentation to learn how to [authenticate and authorize using administrator privilege](https://developers.google.com/workspace/chat/authenticate-authorize-chat-user#admin-privileges).

- **End users:** There is no end user impact or action required.

### Rollout pace

- These features are available now through the [Google Workspace Developer Preview Program](https://developers.google.com/workspace/preview)

### Availability

- New features for the Google Chat API scoped to admin users are available to participants of [Google Workspace Developer Preview Program](https://developers.google.com/workspace/preview).
