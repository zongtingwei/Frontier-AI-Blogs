# User custom fields from the directory coming to the Google Contact Manager

Source: https://workspaceupdates.googleblog.com/2016/03/user-custom-fields-from-directory.html

**Update:**This feature is now live on a gradual rollout. Please allow 3 or more days for feature visibility.

Today, Google Apps administrators use custom fields in the domain directory to store information like Projects, Teams, Languages, and whatever else their organization needs. Showing these fields to users within the Google Contacts user interface has been a popular feature request for many domain administrators, because having this information accessible helps users connect more easily.

In the coming weeks, the Contact Manager at

[contacts.google.com](http://contacts.google.com/)will now show user custom fields from the domain directory. User custom fields will respect the permissions that the domain administrator has set.

*Example:*

- *If you have user custom fields which you’ve set as only visible to administrators and users, this field will only be visible in the Contact Manager to the specified users.*
-  *If you have fields which are visible to anyone at the domain, then these fields will now be shown in the Contact Manager to users within the domain.*

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh-t4odm-jz2deJaWMsPG8jFSiB1yTXE639AHFLxV1QbdFsyjCA50mZZcV6m3O_j8rul-t34MBBT-YAw2pz4OeBV19IrXj8Z9iaf1sXoDvWOHaMG251vAqcnOAWvno1jAHvesNITVrNy-8/s640/Custom+Fields+in+Contact+Manager+with+outline+and+schema.png) | 
| *In the profile above, Profession, Active Projects, and Languages were stored in the "TeamInfo" schema.* | 

**If you’d like to start using user custom fields,**the

[Directory API](https://developers.google.com/admin-sdk/directory/v1/guides/manage-schemas)is already available in Python, Go, Java, Apps Script, PHP, and more, giving administrators flexibility over what fields to add for users. To control whether fields are shown to all domain users or just specified users, use the

[readAccessType property](https://developers.google.com/admin-sdk/directory/v1/reference/schemas/update).


**If you’ve already added user custom fields,**in the coming weeks, any user-visible custom fields that Google Apps administrators have added through APIs will now be visible to users as custom fields in the Contact Manager at

[contacts.google.com](http://contacts.google.com/). To update the schema, use the

[Directory API](https://developers.google.com/admin-sdk/directory/v1/guides/manage-schemas).

Limitations

- Google Apps Sync for Microsoft Outlook users will not see custom fields in the Global Address List.
- Custom fields are not yet supported in the new [Google Contacts preview](http://googleappsupdates.blogspot.com/2016/03/enable-new-google-contacts-for-your.html).

**Launch Details**

*Release track:*

Launching to both Rapid release and Scheduled release on March 31, 2016.

*Rollout pace:*

Gradual rollout (1-3 days for feature visibility).

*Impact:*

All end users

*Action:*

Admin action suggested/FYI

**More Information**

[Help Center](https://support.google.com/mail/topic/3397486)



*Note: all launches are applicable to all Google Apps editions unless otherwise noted*

[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
