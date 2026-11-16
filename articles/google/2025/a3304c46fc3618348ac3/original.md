# Improving the ISEMAIL and ISURL functions in Google Sheets

Source: https://workspaceupdates.googleblog.com/2025/08/improving-isemail-isurl-google-sheets.html

### What’s changing

[=ISURL()](https://support.google.com/docs/answer/3256501)and

[=ISEMAIL()](https://support.google.com/docs/answer/3256503)are two Google Sheets functions that check whether a value is a valid URL or email address, respectively. To ensure more domains and email addresses are properly recognized by these functions, we’re improving the way they are evaluated. Moving forward, properly formatted email addresses and URLs will more accurately return TRUE when passed through =ISEMAIL() or =ISURL().

### Additional details

This change, once fully rolled out, will impact both new uses of these functions as well as existing uses of these functions.

### Getting started

- **Admins:** 
- There is no admin control for this feature.
- **End users:** 
- There is no end user setting for this feature. Visit the Help Center to learn more about [=ISURL()](https://support.google.com/docs/answer/3256501) and [=ISEMAIL()](https://support.google.com/docs/answer/3256503).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially more than 15 days for feature visibility)  starting on August 25, 2025

### Availability

- Available to all Google Workspace customers, Workspace Individual Subscribers, and users with personal Google accounts
