# Google Apps Admin SDK: Introducing the Roles API

Source: https://workspaceupdates.googleblog.com/2015/10/google-apps-admin-sdk-introducing-roles.html

*Posted by Rishi Dhand, Product Manager, Google Apps Admin SDK, and Wesley Chun, Developer Advocate, Google Apps
(Cross-posted on [Google Apps Developer Blog](http://googleappsdeveloper.blogspot.com/2015/10/google-apps-admin-sdk-introducing-roles.html))*

In a Google Apps domain, admin role management (i.e. create, assign, and update admin roles) is a critical function for super admins that helps them distribute admin responsibilities in a more secure manner. Until now, this functionality was only available via the Admin console UI.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjE9O2m3mjSV-CjdpeTyJRqCxntDpe_o4PQX7am-mwhDel7gFuVsGgf35UVYbndyFCl0rtkjw115rHv1WDXT9_QeaGgH3qfx4ppkgLV4ITPwrDt1BhLuAC5U4zPBDGahGGUvFEta1oWVIg/s640/%255BUNSET%255D.png)

*This is what Role management looks like in the Admin console, but now you can also do this programmatically with the Roles API.*

Today’s launch of the

[Roles API](https://devsite.googleplex.com/admin-sdk/directory/v1/guides/manage-roles)(one of the Admin SDK Directory APIs) enables developers to build admin tools that can perform role management programmatically.

This new API will be useful to admins who have built internal admin tools using the Admin SDK and to developers of third-party admin tools. Both can now use the Roles API to provide selective access to Delegated Admins (DAs) to specific admin capabilities within third-party applications.

Here are some examples of use cases where the Roles API can be leveraged:

- A third-party user management app that relies on the Admin SDK to perform various user-related operations can now use the Roles API to selectively show the capabilities of user management DAs, such as creating/deleting users and resetting passwords.
- A mobile device management (MDM) app developer looking to build a tool for access by Mobile Management DAs can use the Roles API to determine the privileges of the logged-in DA and selectively display MDM-related admin functionality.
- Admins (or admin tools) can now programmatically create reports on admin role assignments which can help super admins better manage access to DAs.

[Roles API documentation](https://developers.google.com/admin-sdk/directory/v1/guides/manage-roles). We look forward to helping more admins manage their domains in a more programmatic way so they can focus on more critical aspects of managing their corporate IT infrastructure.


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*

[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
