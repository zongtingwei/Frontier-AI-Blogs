# Google Cloud Directory Sync v4.4.19: A new name and other updates 

Source: https://workspaceupdates.googleblog.com/2016/10/google-cloud-directory-sync-v4419-new.html

In September, we [introduced](https://cloud.googleblog.com/2016/09/introducing-Google-Cloud.html) [Google Cloud](https://www.google.com/cloud/), a portfolio of products, technologies, and services designed for enterprises. Following that announcement, we’re rebranding our Google Apps Directory Sync tool to better reflect the wide variety of products and services it supports. Going forward, Google Apps Directory Sync will be known as **Google Cloud Directory Sync**. In addition to this change, the latest version of Google Cloud Directory Sync will include the features and fixes described below.


**What’s new**


- The GCDS interface now shows only those sync features supported by your domain type. 
- The tool uses the latest Java JRE v1.8, which by default uses TLS v1.2 for HTTPS connections. 
- The GCDS EULA has been updated to include customers who may use a domain covered by the Managed Google Domain Terms.



**What’s fixed**


- “Force new users to change password” is now properly set on account creation. 
- Group memberships are now added properly on initial sync with group creation. 
- Instead of displaying “Connected failed - null” when there is a connection error testing SMTP notifications, GCDS now displays a proper error message. 
- Random passwords for accounts are no longer synced on the first and subsequent syncs; they are now set on the first sync only. 
- Users are now properly provisioned with the defined default password. 
- You can now re-authorize GCDS using a different account, even if GCDS has a valid auth token. 
- You can now perform a sync in GCDS, even if you haven’t configured email notification settings.
- Instead of displaying the raw HTML EULA when installing from the command line, the installer now displays the plain text EULA. 


Check out the [Help Center](https://support.google.com/a/answer/1263028) for more details, and [download](https://support.google.com/a/answer/6120989) the latest version of GCDS.


**Launch Details**

*Release track:*

Launching to both Rapid release and Scheduled release


*[Editions](https://support.google.com/a/answer/7126147):*

Available to all G Suite editions


*Rollout pace:*

Gradual rollout (potentially longer than 3 days for feature visibility)


*Impact:*

Admins only


*Action:*

Admin action required 


**More Information**

[Help Center: About Google Cloud Directory Sync](https://support.google.com/a/answer/106368)

[Help Center: What’s New in Google Cloud Directory Sync](https://support.google.com/a/answer/1263028)



[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
