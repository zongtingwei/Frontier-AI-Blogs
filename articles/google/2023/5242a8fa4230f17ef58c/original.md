# Google Workspace Updates Weekly Recap - September 29, 2023

Source: https://workspaceupdates.googleblog.com/2023/09/release-notes-09-29-2023.html

### 3 New updates

### *Unless otherwise indicated, the features below are available to all Google Workspace customers, and are fully launched or in the process of rolling out. Rollouts should take no more than 15 business days to complete if launching to both [Rapid and Scheduled Release at the same time](https://support.google.com/a/answer/172177). If not, each stage of rollout should take no more than 15 business days to complete.*

**Improved paste values experience in Google Sheets**

Previously, when pasting a number in Google Sheets using *Paste special > Values only*, the content pasted was only the text from the original range of cells. For example, for the date 9/21/2023, *paste values only* would paste the date serial number of 45190. To improve upon this feature, the default for *paste values* for numbers will include values and the number format, meaning all of your numbers will retain their formatting as you are working in Sheets. | Available now to all Google Workspace customers and users with personal Google Accounts.

![Improved paste values experience in Google Sheets](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhvqWhPtSpJgc_XteYd_18Otk6Vg89AI_662_Cf4XV5MzUTDPv5hZUu_U1Ik7Ddx51DYhW2M5sF-Gapmb7L-GMOep12fER1AfH55swLIudtPEz7csZSfDB-AsaE0jZr40Rle0G79bii-XFaENOUZUizhCvxwf3Ia8mH6dt9BxJXmZ2Vtj8xajZG50P3Lv0/s16000/Improved%20paste%20values%20experience%20in%20Google%20Sheets%20.png)

**Different certificates for signing and encrypting messages in Gmail**

If your organization uses different certificates for signing and encrypting messages, you can now [use the Gmail CSE API](https://developers.google.com/gmail/api/reference/rest/v1/users.settings.cse.identities) to upload different encryption and signature public certificates for each user. | Rolling out to [Rapid Release domains](https://support.google.com/a/answer/172177) now; launch to [Scheduled Release domains](https://support.google.com/a/answer/172177) planned for October 9, 2023. | Available to Google Workspace Enterprise Plus, Education Plus, and Education Standard customers. | Visit the Help Center to learn more about using the [Gmail CSE API to manage user certificates](https://developers.google.com/gmail/api/reference/rest/v1/users.settings.cse.identities).



**Allow certificate mismatches for client-side encrypted messages**

In some cases, the email address associated with a user’s certificate might be different from their primary email address — this is known as a certificate mismatch. Admins can now opt to allow certificate mismatches, which means their end users will be able to decrypt and read messages with a mismatch. It should be noted that we recommend allowing certificate mismatches only when this feature is absolutely required for our organization. | Rolling out to [Rapid Release domains](https://support.google.com/a/answer/172177) now; launch to [Scheduled Release domains](https://support.google.com/a/answer/172177) planned for October 9, 2023. | Available to Google Workspace Enterprise Plus, Education Plus, and Education Standard customers. | Visit the Help Center to learn more about [allowing certificate mismatches for client-side encrypted messages in Gmail](https://support.google.com/a/answer/6374496).

### Previous announcements

*The announcements below were published on the Workspace Updates blog earlier this week. Please refer to the original blog posts for complete details.*


**Create, modify, and insert email templates within Groups messages**

When you’re using Groups to send messages, you can save a composed message as a template to reuse in the future. | Learn more about [email templates within Groups messages](http://workspaceupdates.googleblog.com/2023/09/Email-Templates-in-Google-Groups.html).

**Additional space manager capabilities in Google Chat**

We’re adding two new controls to the list of [space manager capabilities in Google Chat](https://workspaceupdates.googleblog.com/2023/03/new-space-manager-capabilities-google-chat.html) that were introduced earlier this year to ensure effective conversations take place in spaces. The new “Manage apps” and “Manage webhooks” options will allow space managers to control the ability of space members to add and remove apps and webhooks to a space. | Learn more about [new space manager capabilities](http://workspaceupdates.googleblog.com/2023/09/additional-space-manager-capabilities-in-google-chat.html).

**Easily link to a specific message in Google Chat**

Building upon the recent updates in Google Chat, such as message views, in-line replies and larger spaces, we’re introducing message linking, an additional feature that helps teams collaborate more effectively. | Learn more about [message linking](http://workspaceupdates.googleblog.com/2023/09/easily-link-to-specific-message-in-google-chat.html).

**Easily add or remove groups of members to a space in Google Chat**

We’re introducing a new app for Google Chat called [Bulk Member Manager](https://workspace.google.com/marketplace/app/bulk_member_manager/927553207499) that enables space managers and space members, who have permission to manage members, to easily add or remove members to or from a space in bulk. | Learn more about the [Bulk Member Manager app](http://workspaceupdates.googleblog.com/2023/09/easily-add-or-remove-groups-of-members-to-space-google-chat.html).

**The next phase of digital whiteboarding for Google Workspace**

In late 2024, we will wind down the [Jamboard](https://workspace.google.com/products/jamboard/) whiteboarding app as well as continue with the [previously planned end of support for Google Jamboard devices](https://support.google.com/a/answer/7374455). | This update impacts all Google Workspace customers who use the Jamboard app or 55-inch Jamboard device. | Learn more about [the winding down of the Jamboard whiteboarding app](http://workspaceupdates.googleblog.com/2023/09/the-next-phase-of-digital-whiteboarding-for-google-workspace.html).

**Updates regarding the transition from spaces organized by topic to in-line threading in Google Chat**

In 2022, we introduced in-line threading for Google Chat and since March 2023, all newly created spaces in Google Chat are in-line threaded by default. On September 30, 2023, we will begin taking the next step toward a single, streamlined flow of conversation in Google Chat: all existing spaces organized by conversation topic will be upgraded to the in-line threaded experience. We’d like to share more information regarding the migration, what to expect, as well as what’s next for Google Chat. | Learn more about [in-line threading in Google Chat](http://workspaceupdates.googleblog.com/2023/09/in-line-threading-transition-update-september-2023.html).

**Client-side encryption in Gmail is now available on mobile devices**

We’re expanding [client-side encryption in Gmail](https://workspaceupdates.googleblog.com/2023/02/client-side-encryption-for-gmail-generally-available.html) to Android and iOS devices, so you can read and write encrypted messages directly from your device. | Learn more about [client-side encryption in Gmail on mobile devices.](http://workspaceupdates.googleblog.com/2023/09/gmail-client-side-encryption-mobile.html)

**Beginning September 30, 2024: third-party apps that use only a password to access Google Accounts and Google Sync will no longer be supported**

Google Workspace will no longer support the sign-in method for third-party apps or devices that require users to share their Google username and password. | Learn more about [Access to Less Secure Apps (LSA)](http://workspaceupdates.googleblog.com/2023/09/winding-down-google-sync-and-less-secure-apps-support.html).
