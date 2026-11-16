# Beginning September 30, 2024: third-party apps that use only a password to access Google Accounts and Google Sync will no longer be supported

Source: https://workspaceupdates.googleblog.com/2023/09/winding-down-google-sync-and-less-secure-apps-support.html

**\[Update - April 29, 2025\]:**Less Secure Apps will no longer be supported as of May 1, 2025.


**\[Update - February 12, 2025\]:**Less Secure Apps will no longer be supported as of March 14, 2025.


**\[Update - January 27, 2025\]:**We have resumed rollout and final disablement is planned for March 2025. We will follow-up with a specific date in the coming weeks.

**\[Update - October 15, 2024\]:**Rollout for this update has been paused for the remainder of the year and will resume in January 2025. In the interim, GoogleSync and Less Secure Apps will continue to function as usual. We’ll share another update here when rollout resumes.

### What’s changing

As part of our commitment to user safety, Google Workspace will no longer support the sign-in method for third-party apps or devices that require users to share their Google username and password. This antiquated sign-in method, known as Less Secure Apps (LSAs), puts users at an additional risk since it requires sharing Google Account credentials with third-party apps and devices that can make it easier for bad actors to gain unauthorized access to your account.

Instead, you’ll need to use the option to Sign-In with Google, which is a safer and more secure way to sync your email to other apps. Sign-in with Google leverages industry standard and more secure OAuth method of authentication already used by the vast majority of third-party apps and devices.

We [previously announced this change in 2019](https://workspaceupdates.googleblog.com/2019/12/less-secure-apps-oauth-google-username-password-incorrect.html), and are now ready to share an updated timeline regarding this change:


**Access to Less Secure Apps (LSA) will be turned off in two stages:**

1. **Beginning June 15, 2024:**
2. The LSA settings will be removed from the Admin console and can no longer be changed. Enabled users can connect during this time, but disabled users will no longer be able to access LSAs. This includes all third-party apps that require password-only access to Gmail, Google Calendar, Contacts via protocols such as CalDAV, CardDAV, IMAP, SMTP, and POP. 
3. The IMAP enable/disable settings will be removed from users’ Gmail settings.
4. If you’ve been using LSAs prior to this date, you can continue using them until September 30, 2024.
5. **Beginning September 30, 2024:**
6. **Access to LSAs will be turned off for all Google Workspace accounts.** CalDAV, CardDAV, IMAP, POP and Google Sync will no longer work when signing in with just a password — you will need to [login with a more secure type of access called OAuth](https://support.google.com/a/answer/6260879).

**As part of this change, Google Sync will also be sunsetted:** 

- **Beginning June 15, 2024:** New users will not be able to connect to Google Workspace via Google Sync.

- **September 30, 2024:** Existing Google Sync users will not be able to connect to Google Workspace. Here is how you can [transition your organization off Google Sync](https://support.google.com/a/answer/9750173?sjid=2283771315733416322-NA). To find Google Sync usage in your organization, please go to the Admin Console, navigate to *Devices > Mobile & Endpoints > Devices, and filter by Type: Google Sync*.

See below for more specific guidance for admins, end users, and developers regarding this change.

### Who’s impacted

Admins and end users

### 

Getting Started

**Admins**

**Preparing your end users**

In order for your end users to continue using these types of apps with their Google Workspace accounts, they must [switch to a more secure type of access called OAuth](https://support.google.com/a/answer/6260879). You’ll receive more information via email with affected users in your organization in the coming months. We recommend that you **share the user instructions** (included below) to help them make the necessary changes.

**Mobile Device Management (MDM) Impact**

If your organization uses a mobile device management (MDM) provider to configure IMAP, CalDAV CardDAV, POP or Exchange ActiveSync (Google Sync) profiles, these services will be phased out according to the timeline below:


**Scanners and other devices**

If you have scanners or other devices using simple mail transfer protocol (SMTP) or LSAs to send emails, you’ll need to either: configure them to use OAuth, use an alternative method, or configure an App Password for use with the device.

**End users**

If you are using an app that accesses your Google Account with only a username and password, take one of the following actions to continue to access your email, calendar, or contacts. **If you do not take one of the following actions by September 30, 2024, you will begin receiving an error message that your username-password combination is incorrect and you will not be able to log in.** 


**Email Applications**


**Calendar Applications**

- If your Google Workspace account is linked to the calendar app in **iOS or MacOS** and uses only a password to login, you’ll need to remove and re-add your account to your device. When you add it back, select “sign in with Google” to automatically use OAuth. [Read more](https://support.google.com/calendar/answer/99358?hl=en&ref_topic=3417969).


**Contacts Applications**

- If your Google Workspace account is syncing contacts to iOS or MacOS via CardDAV and uses only a password to login, you’ll need to remove your account. When you add it back, select “sign in with Google” to automatically use OAuth. [Read More](https://support.google.com/contacts/answer/2753077?hl=en&co=GENIE.Platform=iOS).
- If your Google Workspace account is syncing contacts to any other platform or app via CardDAV and uses only a password to login, switch to a method that supports OAuth.

**All Other Applications**

If the app you are using does not support OAuth, you will need to [switch to an app that offers OAuth](https://support.google.com/a/answer/6260879#alternatives) or create an [app passwor](https://support.google.com/mail/answer/185833)d to access these apps.




**Developers**

To maintain compatibility with Google Workspace accounts, update your app to use OAuth 2.0 as a connection method. To get started, follow our developer guide on [using OAuth 2.0 to access Google APIs](https://developers.google.com/identity/protocols/OAuth2). You can also refer to our guide on [OAuth 2.0 for mobile & desktop apps](https://developers.google.com/identity/protocols/OAuth2InstalledApp).

**Users with personal Google accounts:**In the coming weeks we will be removing the IMAP enable/disable toggle from your Gmail settings. IMAP access is always enabled over OAuth and your current connections will not be impacted. No action is required of users.

### Availability

- This change impacts all Google Workspace customers.
