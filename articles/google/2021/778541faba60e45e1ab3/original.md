# Enhanced admin controls for Gmail IMAP

Source: https://workspaceupdates.googleblog.com/2021/03/enhanced-admin-controls-for-gmail-imap.html

### Quick launch summary

You can now enable Gmail IMAP and Gmail POP separately and enable access via IMAP on a per-app basis in the Admin console.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEioYIa3uuDc4kmgMyNR-gdHkiO0mvbKt4Xg8K7-H3W0zqtz0ItJ8nq3DpRl6kMwYw_07UJX3eIrVyIDa-FC8HyUbmCROkIgqG4rlv93HpsZLgI1RoYWMOJz7Lev3LUW7R-Qf1J8t6gKfJI/w640-h232/Gmail+IMAP.png)

In addition to granularly allowing mail clients to sync via IMAP and/or POP, there’s also a new option to specify a list of OAuth IDs, which are the approved IMAP clients that your users are allowed to use. For example, you may choose to allow your users to use the default mail app on mobile devices and desktop computers. By default, all IMAP clients will be allowed unless this feature is explicitly enabled. Note that [IMAP clients can only be restricted if they support OAuth](https://support.google.com/a/answer/6260879).

### Getting started

- **Admins**: This feature will be OFF by default and can be enabled at the domain or organizational unit (OU) level. Visit the Help Center to learn more about [turning IMAP options on or off for your organization.](https://support.google.com/a/answer/105694?hl=en#zippy=%2Cturn-pop-and-imap-access-on-and-off)
- **End users**: There is no end user setting for this feature. End users will only be able to use the allowlisted IMAP clients approved by admin.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on March 2, 2021

### Availability

- Available to Google Workspace Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, and Enterprise Plus, as well as G Suite Basic, Business, Nonprofits, Education, and Enterprise for Education customers
- Not available to Google Workspace Essentials customers
