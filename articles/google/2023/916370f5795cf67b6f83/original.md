# Contacts delegates can now update labels and manage “Other” contacts

Source: https://workspaceupdates.googleblog.com/2023/05/contacts-delegates-can-update-labels-and-manage-other-contacts.html

### \[Update - October 12, 2023\]: [Please refer to this post for an updated timeline and more information regarding this change](https://workspaceupdates.googleblog.com/2023/10/review-contacts-delegates-by-november-13-2023.html).

### What’s changing

We’re updating the functionality for delegated users to manage contact labels on behalf of their delegator via contacts.google.com. While this functionality was previously available in Gmail, they can now be managed directly at the source: Contacts. This will happen in two phases:

Beginning this month, delegators will be prompted to review and re-approve access for their existing delegates. **If existing delegates are not re-approved before July 2023, they will lose access to manage contacts.** See below for guidance.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEitedMrboMCfCECoiARYqzHITnPHG6evJp6AdB7ocmZ2SsXiXJPBB3fkDZYTPaiMtfya9C7FTC_RtiOYMouiZfjHKHGFVKNXKP79qUnCN88j0V8d-xKiQKPUxkXqFMxO-3WWZrdSYNDfs4-_VB7Xyk7Mg38FTZgFWfWif3QeFSpc4f3RPuu3JAl-m1l/s16000/unnamed.png)

Additionally, Admins can make these adjustments for users in their domain using the [Admin SDK API](https://developers.google.com/admin-sdk/contact-delegation/reference/rest) to remove and re-add the contacts delegate privilege.

Beginning July 2023,  all users who have been approved or assigned as Contacts delegates will be able to [update labels and manage Other contacts](https://support.google.com/contacts/answer/2590392).

### Who’s impacted

Admins and end users

### Why it’s important

For many of our customers, administrative support for managing inboxes is business critical — this includes making sure that contacts are properly sorted and labeled.

### Getting started

- **Admins:** Use our Developer Documentation to learn more about [using the Admin SDK API to delegate access](https://developers.google.com/admin-sdk/contact-delegation/reference/rest) or visit the Help Center to learn more about [delegating a user's contacts](https://support.google.com/contacts/answer/2590392).
- **End users:** 
- **Delegators:**
- Beginning May 2023, you’ll see a prompt in [Contacts](http://contacts.google.com) to review those who currently have Contacts delegation for your contacts.
- Beginning July 2023, those with [assigned and approved delegation](https://support.google.com/contacts/answer/2590392) will be able to update labels and manage Other contacts on your behalf.
- **Delegates:** Visit the Help Center to learn more about [updating labels and managing Other contacts for delegators](https://support.google.com/contacts/answer/2590392).

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (up to 15 days for feature visibility) starting on May 26, 2023

### Availability

- Available to all Google Workspace customers
