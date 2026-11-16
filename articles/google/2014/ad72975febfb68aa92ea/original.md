# New ‘User Security Management’ privilege for delegated admins

Source: https://workspaceupdates.googleblog.com/2014/07/new-user-security-management-privilege_17.html

Currently there are a number of user security management features that are available only to super admins. To increase flexibility, our goal is to provide granular privileges so that some of these security features can be delegated to non-super admins.


To that end, we have created a new privilege called ‘User Security Management’ that allows delegated admins to perform the following actions for a specific user:


1. Enforce or disable 2-step verification for a given user
2. Disable a user's Login Challenge for 10 minutes
3. Retrieve/revoke application specific passwords
4. Retrieve/revoke 3-legged OAuth (3LO) tokens

In the past, delegated admins with any existing role with the ‘Users’ privilege were already able to disable 2-step verification for individual users. With this launch, these delegated admins will automatically get ‘User Security Management’ privileges to ensure they continue to have access to disable 2-step verification.


If an admin creates a new custom role, he/she will have the ability to selectively enable ‘Users’ or ‘User Security Management’ or both privileges going forward.


Release track:

Rapid release and Scheduled release


For more information:

[https://support.google.com/a/answer/1219251#user\_security](https://support.google.com/a/answer/1219251#user_security)


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*

[**whatsnew.googleapps.com**](http://whatsnew.googleapps.com/)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://fusion.google.com/add?source=atgs&feedurl=http%3A//feeds.feedburner.com/GoogleAppsUpdates)
