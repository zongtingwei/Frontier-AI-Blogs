# Available in open beta: prevent sensitive changes by locking Groups

Source: https://workspaceupdates.googleblog.com/2024/12/locked-groups-open-beta.html

### What’s changing

Admins can now label a [Google Group](https://support.google.com/a/answer/33329?hl=en) as “Locked,” which will heavily restrict changes to group attributes (such as group name & email address) and memberships. This will help admins who sync their groups from an external source and want to prevent getting out of sync, or who want to restrict changes to sensitive groups. This feature will be available in open beta, which means no additional sign-up is required.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgVa-BTi_wl2NaFzDKhXMC0fCi8iaj_1dXKphC96GfKvDfTARlyjaD8_XMjuVDVyDcrTZzWEg1n_bQ9DdPZiyc5okMkK0temUlDmgU_jhR16hix-UGEIdG7ghZkNbuOCBeB7XOe6KXK59-s4hjx5s__TPhcnnKdbKtr4r-rayHyCVP6y_ciTBWl9R-jw5Q/s16000/lckgr1.png)

*The Group Details page in the Admin console shows a “Locked” label on the group, with the message*

*“You can’t update this group - it might be managed by an external identity system.”*

### Who’s impacted

Admins

### Why it’s important

If you use third-party tools, like Entra ID, to manage group synchronization, you may encounter inconsistencies when modifications are made to these groups, like adding or removing members, for example. To help address this, we’re introducing the option to “lock” a group, which will prevent modifications within Google Workspace and help maintain synchronization with the external source.

When a group is locked, only certain admins\* can modify:

- The group name, description, email, and alias(es)
- Group labels
- Memberships (adding or removing members) and member restrictions
- Membership roles
- Delete the group
- Set up a new membership expiry

When a group is locked, access and content moderation settings are not affected, this includes:

- Who can post
- Who can view members
- Who can contact members
- Membership removals due to an existing membership expiry
- Access or content moderation settings

*\*Super Admins, Group Admins, and Group Editors with a condition that includes “Locked Groups”*

### Additional details

[Cloud Identity Groups API](https://cloud.google.com/identity/docs/how-to/setup).

### Getting started

- **Admins:** Visit the Help Center to learn more about [locking groups](https://support.google.com/a/answer/15634160) and [assigning the Group Editor role with conditions](https://support.google.com/a/answer/9807615#zippy=%2Cassign-roles-to-one-user%2Cassign-a-role-to-several-users-at-once%2Cassign-a-role-to-a-group%2Cassign-a-role-to-a-service-account). Use our developer documentation to learn more about managing locked groups with the [Cloud Identity Groups API](https://cloud.google.com/identity/docs/how-to/setup) (beta version).
- **End users:** There is no end user action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on December 10, 2024

### Availability

- **Enterprise** Standard and Plus
- **Enterprise Essentials** Plus
- **Education** Standard and Plus
- Also available to **Cloud Identity Premium** customers
