# Admins can now see and edit user recovery information

Source: https://workspaceupdates.googleblog.com/2019/08/admins-can-edit-user-recovery-security-details.html

### What’s changing

G Suite admins can now view and edit their users’ recovery information, such as backup email addresses and linked phone numbers. We also use this information to verify login requests and increase account security. By making sure your users have accurate and up-to-date information you can help
[make their accounts more secure](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html).

### Who’s impacted

Admins only.
### Why you’d use it

This feature was developed based on customer feedback. Security and recovery information is important for many account verification processes, such as
[login challenge](https://support.google.com/a/answer/6002699?hl=en). To learn more about how adding recovery information can significantly increase the security of your account,

[see this blog post](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html).

Giving admins the ability to view and edit this information will mean they ensure more accounts have up-to-date recovery information, and increase the accuracy of the recovery information attached to G Suite accounts. This will help:

- Make it easier for users to access their account if locked out.
- Increase challenges and identification of suspicious login attempts to help to keep malicious actors out.
- Enable admins to provide direct support to users who are locked out of their account.

You can still

[add employee ID as a login challenge](https://support.google.com/a/answer/9022736)for extra security as well.

### How to get started

- **Admins**: There are three ways admins can currently manage recovery information:
- Individual user accounts: Go to *Admin Console > Users > Individual User > Security > Recovery information > Edit*. You’ll be able to edit individual user recovery information directly.
- Bulk user upload tool (CSV): Use the bulk upload tool at Admin Console > Users to update in bulk. See the edit accounts with a spreadsheet section of [this Help Center article](https://support.google.com/a/answer/40057) for details.
- API: Use the [Admin SDK Directory API](https://developers.google.com/admin-sdk/directory/v1/reference/users).
- **End users**: No action needed, but can add recovery information by going to [myaccount.google.com](http://myaccount.google.com/).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjvJUhbMfiZpV66ic3eHmMK240y0sWfgAiI9x6gUz1hiqsTTAfXPpCZc1i_NnV4phq_lRfL9ijZBoPvYJbHvhtiiMGUJJKLHDJIJoFMccajMbR4AxxOMj8qyfQHSVEgqA3tYjWu2bGQpNA/s640/admin+console+edit+recovery+info.gif)

### Helpful links

- [Help Center: Add several users at once](https://support.google.com/a/answer/40057) 
- [Admin SDK Directory API: Manage everything in your domain](https://developers.google.com/admin-sdk/directory/) 
- [Google security blog: How effective is basic account hygiene at preventing hijacking](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html) 

### Availability

**Rollout details**

- [Rapid Release domains](https://support.google.com/a/answer/172177): Full rollout (1-3 days for feature visibility) starting on August 14, 2019
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1-3 days for feature visibility) starting on August 14, 2019

**G Suite editions**

Available to all G Suite editions.

**On/off by default?**

This feature will be ON by default.

**Stay up to date with G Suite launches**
