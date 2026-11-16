# An update on secondary calendar lifecycle changes and a new API

Source: https://workspaceupdates.googleblog.com/2026/03/an-update-on-secondary-calendar-lifecycle-changes-and-a-new-API.html

We recently [announced](https://workspaceupdates.googleblog.com/2025/11/secondary-calendar-management-with-dedicated-owners.html) a change to the ownership model of secondary calendars to improve data governance. As part of this, we emailed impacted customers to let them know that orphan secondary calendars would be deleted starting on April 27, 2026.

Since that announcement, we’ve received valuable feedback that to properly manage this new lifecycle, customers need better programmatic tools to handle secondary calendar data before it gets deleted.

To ensure you have the time and tools necessary to manage this transition smoothly, we are making two important updates:

1. We are launching a new API endpoint by the end of June to transfer secondary calendars within your organization.
2. We are postponing the secondary calendar lifecycle changes to **October 5, 2026** for non-personal Workspace accounts.


**Coming soon: new API endpoint to transfer secondary calendars**

In the coming months, we’ll introduce a new endpoint in the [Calendar API](https://developers.google.com/workspace/calendar/api/v3/reference) that will allow developers to programmatically transfer the ownership of secondary calendars. This endpoint will require the [Calendar administrator privilege](https://support.google.com/a/answer/1219251#calendar).

The API will mirror the existing capabilities in the Admin console—transferring secondary calendars within the same organization without requiring confirmation by the receiving user—and introduces the additional flexibility to transfer individual calendars.

The new API endpoint will be available for integration by **June 2026**. An announcement and technical documentation will be published when the API goes live.

**Extended deadline for lifecycle changes**

To give your teams ample time to adjust their workflows and integrate with the new API endpoint, we are officially pushing back the enforcement date for the secondary calendar lifecycle changes for non-personal Workspace accounts.

The new policy—where secondary calendars are permanently deleted upon the deletion of the owner's account—will now take effect on **October 5, 2026**, for non-personal Workspace accounts.

Until then, we will run a regular process for orphan calendars that auto-assigns ownership to a user who has “Make changes and manage sharing” access. This process will stop on October 5, 2026. Instead, make sure to ask the owner to transfer relevant secondary calendars to a colleague before they leave - or make sure an administrator executes the transfer using the Admin console or the new API endpoint.

Note that the changes to the secondary calendar lifecycle will still take effect on April 27, 2026, for users with personal Google accounts.

**Additional details**

Secondary calendars owned by an organization must be owned by a user within that same organization, and ownership transfers are restricted to users in the same domain. However, you can continue to share calendars with users outside your organization—including with high-level permissions such as "Make changes and manage sharing"—provided your [organization policies](https://knowledge.workspace.google.com/admin/calendar/set-google-calendar-sharing-options?hl=en) allow it.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj83e-MlNsnGs3QT45Au8Xt2AYU848AKyR-WnmXw9CRDBfMvBXIgeppEqbSZ-lcPNXYpgvMefVR_Sg-XX_Ynjv87rkbgueEEpgBtyYXVGrtUDaimCOr6pA6jnU5RKv1bNPr-YgTb-GIhmfOrgT_4XMSOLVXlKpkcLqeA_LJmUwPC4NesJ6MFn8JHn-XKLE/s16000/Secondary%20calendar%20lifecycle%20changes%20and%20a%20new%20API%206773-1.png) | 
| Example of a secondary calendar owned by the dwelling.com organization, with elsonl@dwelling.com as owner | 

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgzEt4BgsMdvVmaYO5Q0-cSnuevdA1ZoQEg8v9fAjGxtOn9eginsQlJIzolG9ddeSPd0LGosA_ZrLPqyv4uDomHLVEk-9bYuAFzWGQ6BATxf001miDJRnYG9E86-st338Fr-eQO5hrvYsTklsNsfiRPNAvPGRUhQ8vBl8gX7UY0HeO7ey3PO6Xv_99SDPM/s16000/Secondary%20calendar%20lifecycle%20changes%20and%20a%20new%20API%206773-2.png) | 
| Example of a personal secondary calendar (not owned by an organization), with amandahayes@gmail.com as owner | 

### Getting started

- **Admins:** Stay tuned for more details on the new API endpoint when it launches.
- **End users:** There is no end user setting for this feature. End users can already transfer secondary calendars to other users within their organization. Visit the Help Center to [learn more](https://support.google.com/calendar/answer/78739).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177)
- **New API endpoint:** Gradual rollout (up to 15 days for feature visibility) starting in June (to be announced on Workspace Updates blog when available)
- **Secondary calendar lifecycle change:** Gradual rollout (up to 15 days for feature visibility) starting on October 5, 2026
- Users with personal Google accounts
- **Secondary calendar lifecycle change:** Extended rollout (potentially longer than 15 days for feature visibility) starting on Apr 27, 2026

### Impact

- All Google Workspace customers and users with personal Google accounts are impacted by these changes

### Resources

- Google Workspace Admin Help: [Cancel or transfer events or secondary calendars before deleting a user](https://knowledge.workspace.google.com/admin/calendar/cancel-or-transfer-events-or-secondary-calendars-before-deleting-a-user)
- Google Workspace Admin Help: [Create a group calendar](https://knowledge.workspace.google.com/admin/calendar/create-and-share-a-group-calendar#create_a_group_calendar)
- Google Help: [Transfer calendars or events in Google Calendar](https://support.google.com/calendar/answer/78739)
- Google Help: [Create a new calendar](https://support.google.com/calendar/answer/37095)
- Google Workspace Updates  Blog: [Improving secondary calendar management with dedicated owners](https://workspaceupdates.googleblog.com/2025/11/secondary-calendar-management-with-dedicated-owners.html)
