# Manage groups programmatically with the Cloud Identity Groups API beta 

Source: https://workspaceupdates.googleblog.com/2020/08/new-api-cloud-identity-groups-google.html

### What’s changing

We’re launching a new Cloud Identity Groups API. This will enable you to create and manage Google Groups and their memberships for your domain via API. Previously, API support for group management was available only via the Admin SDK and therefore was accessible only to domain admins. With this launch, the APIs can be accessed by admins as well as non-admins. Once you create groups via the API, you can view and manage them through the Google Groups web UI (groups.google.com), through the Admin console, or via the API.

Using the new API you can:

- Create and delete groups
- See and update group metadata
- Add members to and remove members from a group
- Modify member roles within a group

See our developer documentation for more details on [how to use the Cloud Identity Groups API](https://cloud.google.com/identity/docs/reference/rest).

### Who’s impacted

Admins, developers, and end users

### Why you’d use it

Groups are an important tool to manage communication, access, and security for organizations. Adding the ability to create and manage groups via an API can help make group management more scalable and efficient.

### Additional details

**Available to admins, developers, and end users**

Business teams can create and manage groups they own without being granted admin permissions, preventing them from managing additional, unnecessary groups and saving the admin team time. This allows teams to manage their work more efficiently without creating any security risks from assigning admin permissions when they are only needed for this specific task.

### Getting started

- **Admins and developers:** This is available to all users in beta. See our developer documentation for more details on [how to use the Cloud Identity Groups API](https://cloud.google.com/identity/docs/groups).
- **End users:** End users can use the API within the scope they have to create and manage groups. See our developer documentation for more details on [how to use the Cloud Identity Groups API](https://cloud.google.com/identity/docs/groups).

### Rollout pace

- This feature is available now for all users in beta.

### Availability

- Available to all G Suite customers
