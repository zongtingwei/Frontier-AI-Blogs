# Better Google Drive auditing and reporting in the Admin console and Reports API

Source: https://workspaceupdates.googleblog.com/2016/09/better-google-drive-auditing-and.html

To help Google Apps admins monitor and analyze their organizations’ Google Drive content, we offer audit logs in the **Reports > Audit > Drive** section of the Admin console, as well as via the [Reports API](https://developers.google.com/admin-sdk/reports/v1/get-start/getting-started). Today’s launch brings the following improvements to that reporting, making it even more useful for you:


- If a user outside of your domain views or takes action on a document explicitly shared with them (as an individual or as part of a specific group), we will now show that event and that user’s details. Previously, this would be recorded as an anonymous user event.

- If a user outside of your domain takes action on a document shared with the public via link sharing, we will now show that event in the audit logs as an anonymous user edit event. Previously, only anonymous user views were recorded.

- In addition to the [customer usage](https://developers.google.com/admin-sdk/reports/v1/reference/usage-ref-appendix-a/customers-docs) and [user usage](https://developers.google.com/admin-sdk/reports/v1/reference/usage-ref-appendix-a/users-docs) reports already in the Reports API, we will now show aggregated statistics around user behavior, like creating, editing, viewing, and trashing. These new metrics will *only* be accessible via the Reports API.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgycELuCIJpPOR_PMZQ4tDKNebt6XzrHXT4emE0SvFkNXldHEKpG0pSGWcTp_YeVymsUb53kMd4ldL9Mk8hiIQmHlHq44UCDNIQiAI5aZvmUYlf6DBVig_TyYHVrLnl44txRrYS5NbzXq4/s640/Drive+auditing+improvements.png)


**Please note that the first two features above are only available to customers with Google Apps Unlimited and Google Apps for Education.**


**Launch Details**

*Release track:*

Launching to both Rapid release and Scheduled release


*Rollout pace:*

Full rollout (1–3 days for feature visibility)


*Impact:*

Admins only


*Action:*

Admin action suggested/FYI


**More information**

[Help Center: Drive audit log (Google Apps Unlimited)](https://support.google.com/a/answer/4579696)


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*


[**Launch release calendar**](https://apps.google.com/whatsnew/calendar/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
