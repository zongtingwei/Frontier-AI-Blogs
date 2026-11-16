# Change to Mail Service in Apps Script

Source: https://workspaceupdates.googleblog.com/2016/03/change-to-mail-service-in-apps-script.html

*Posted by Saurabh Gupta, Product Manager, Google Apps Script*

*(Cross-posted on[Google Apps Developer Blog](http://googleappsdeveloper.blogspot.com/2016/03/change-to-mail-service-in-apps-script.html))*

There are two ways to send email in Apps Script: MailApp's

[sendEmail](<https://developers.google.com/apps-script/reference/mail/mail-app#sendEmail(Object)>)and GmailApp's

[sendEmail](<https://developers.google.com/apps-script/reference/gmail/gmail-app#sendEmail(String,String,String)>)method. One of the differences between these two methods is that the MailApp’s sendEmail method doesn’t require the developer to be a Gmail user. For example, a Google Apps customer who doesn’t use Gmail, but uses Apps Script instead, can send emails through MailApp but not GmailApp.

Starting on September 13, 2016, users with free public Google Accounts (consumers) and

[Google Apps for Education](http://google.com/edu/products/productivity-tools)and

[Google Apps Free edition](http://support.google.com/a/answer/2855120)users, will be required to have Gmail access to send messages through Apps Script’s Mail Service. Consumers can

[enable Gmail on their Google account](http://support.google.com/accounts/answer/72198)after signing-in—note your Gmail will then become the primary address of your Google account. Administrators of Google Apps domains (Education and Free edition only)

[can use the Admin console to turn on Gmail](https://support.google.com/a/answer/57919)for their domain.

This change does not require any updates to your code. You can continue to use MailApp as before; just make sure that you have signed up for Gmail. We realize that sometimes these changes are disruptive to our developers, but we can assure you that we put lot of care and deliberation into this process.

[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
