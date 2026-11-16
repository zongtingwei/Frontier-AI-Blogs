# Updated version of Google Apps Migration for Microsoft Outlook®

Source: https://workspaceupdates.googleblog.com/2015/10/updated-version-of-google-apps.html

An updated version of Google Apps Migration for Microsoft Outlook® (GAMMO) is now available:


What's New


- Click-To-Run editions of Outlook 2013 and Outlook 2016 are now supported.
- Windows 10 is now supported.
- Migrates email using the Gmail API.
- Removed deprecated 2-legged OAuth command line options -- **google\_consumer\_key** and **--google\_consumer\_secret**.
- Support Service Account authentication to migrate on behalf of a user from command line using **--service\_account\_json\_path** option. See [Run migration from command line](https://support.google.com/a/users/answer/181240) for details.
- Optionally collect and report crash data.


What's Fixed


- Email migration is more resilient to throttling and network or server failures with improved retries with exponential backoff.
- Empty email folders on the source are migrated as labels to Gmail.
- Messages in Outlook’s Deleted Items now are correctly migrated to Trash.
- GAMMO now allows graceful cancellation of a running migration.
- Other minor UI issues.


**Launch Details**

*Release track:*  

Launching to both Rapid release and Scheduled release


*Rollout pace:* 

Full rollout (1-3 days for feature visibility)


*Impact:* 

Admins only


*Action:* 

Admin action suggested/FYI


**More Information**
[What’s New in GAMMO](https://support.google.com/a/users/answer/1283788)


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*


[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
