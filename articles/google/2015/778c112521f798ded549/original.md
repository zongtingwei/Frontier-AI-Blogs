# Updated version of Google Apps Migration for Microsoft Exchange® 

Source: https://workspaceupdates.googleblog.com/2015/11/updated-version-of-google-apps.html

An updated version of Google Apps Migration for Microsoft Exchange® (GAMME) is now available:


**What’s New**

- Service Accounts and OAuth 2.0 tokens are now used for data migration authorization. This replaces the deprecated OAuth 1.0 protocol.
- GAMME now uses the [Gmail API](https://developers.google.com/gmail/api/) for mail migration and label creation, replacing the Email Migration API v2 and Email Settings API, respectively.
- Reserved labels are now prefixed with an underscore to ensure proper nesting in the Gmail web interface. For example, a folder named "Inbox/Receipts" is migrated as "\_Inbox/Receipts."
- If the migration user list includes a user that doesn't exist or there's an authorization issue, GAMME now detects the problem in all cases and doesn't try to migrate that user. Previously, GAMME would try each message individually and the failure would take a longer time.
- Minor UI and logging improvements.

**What’s Fixed**

- Multiple labels with names more than 225 characters long could cause a crash. 
- Messages in subfolders of Deleted Items were not being correctly marked as Trash in Gmail.
- Messages migrated from Exchange Public Folders to Google Groups show sender as "unknown@googlegroups.com."
- GAMME would crash if any command line flag or setting content included "%s."
- GAMME would fail to migrate the sender SMTP address in some rare cases.
- IMAP commands and responses in the logs were sometimes truncated.

**Launch Details**

*Release track:*  

Launching to both Rapid release and Scheduled release


*Rollout pace:* 

Full rollout (1-3 days for feature visibility)


Impact: 

Admins only


Action: 

Admin action suggested/FYI


**More Information**
[What’s New in GAMME](https://support.google.com/a/answer/162794)

*Note: all launches are applicable to all Google Apps editions unless otherwise noted*


[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
